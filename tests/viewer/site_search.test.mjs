import test from 'node:test';
import assert from 'node:assert/strict';
import {mkdtemp, mkdir, writeFile, readFile, rm, readdir} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {gzipSync, gunzipSync} from 'node:zlib';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import {createRequire} from 'node:module';
import {runInNewContext} from 'node:vm';
import {normalizeQuery, normalizeText, trigrams, candidateShards, searchDocument, resultUrl, readPackedJSON} from '../../html/site-search-core.mjs';
import {searchPageUrl, mountSiteSearch, shownResultLimit} from '../../html/site-search.mjs';
import {markdownDocument, buildIndex, checkIndex} from '../../tools/build_site_search.mjs';

const source = text => ({path:'src/example.c', title:'example.c', kind:'source', text, sections:[]});
test('Routing has no false negatives for shared Unicode normalization and short queries', async()=>{
  const records=[source('İstanbul 😀abc Name\r\nПРИВЕТ\nΟΣ τέλος'), source('a lone x and punctuation +='), source('other')];
  const routing=Object.create(null);
  records.forEach((record,index)=>{for(const gram of trigrams(normalizeText(record.text))) (routing[gram] ||= []).push(index);});
  for(const query of [' İstanbul ','i\u0307s','😀','\ude00ab','ПРИВЕТ','прив','ΟΣ',' x ','+=','\r\n','name']){
    const candidates=candidateShards(query,routing,records.length);
    for(let index=0;index<records.length;index++) if(await searchDocument(records[index],query)) assert(candidates.includes(index),query);
  }
  assert.deepEqual(candidateShards('x',routing,3),[0,1,2]);
  assert.deepEqual(candidateShards('😀',routing,3),[0,1,2]);
  assert.deepEqual(candidateShards('  ',routing,3),[]);
  assert.deepEqual(candidateShards('absent-zebra',routing,3),[]);
  assert.equal(normalizeQuery('  İX '),'i\u0307x');
});

test('Unicode expansion, non-BMP text, CRLF and lone CR preserve physical source locations',async()=>{
  const doc=source('İ\r\n😀prefix İtarget\rfinal\n');
  const match=await searchDocument(doc,'İtarget');
  assert.equal(match.match,'İtarget');assert.equal(match.line,2);
  assert.equal((await searchDocument(doc,'final')).line,3);
  assert.equal((await searchDocument(doc,'i')).match,'İ');
  assert.equal((await searchDocument(source('aaa'),'aa')).matches,1);
});

test('Common short searches yield and can be cancelled during one large document',async()=>{
  let cancelled=false;
  await assert.rejects(searchDocument(source('a'.repeat(25000)),'a',{
    cancelled:()=>cancelled,yieldControl:async()=>{cancelled=true;},
  }),error=>error.name==='AbortError');
});

test('Markdown indexes visible prose, link labels, code and actual anchors',async()=>{
  const text='<a id="stable-method"></a>\n## Visible *Heading*\n\nA **needle** [label](https://not-visible.example/hidden-url).\n\n### Details\n\n```c\nint code_only_sentinel = 42;\n```\n\n## Other heading\n\nSecond prose.\n\n## Other heading\n\nLast prose.\n';
  const doc=markdownDocument('docs/test.en.md',text);
  assert(doc.text.includes('A needle label.'));assert(!doc.text.includes('hidden-url'));
  assert.equal((await searchDocument(doc,'code_only_sentinel')).anchor,'stable-method');
  assert.equal((await searchDocument(doc,'Second prose')).anchor,'other-heading');
  assert.equal((await searchDocument(doc,'Last prose')).anchor,'other-heading-1');
  assert.equal((await searchDocument(doc,'needle label')).line,null);
  const collision=markdownDocument('docs/test.md','<a id="repeat"></a>\n\n# Repeat\n\n## Repeat\n\nactual repeat');
  assert.equal((await searchDocument(collision,'actual repeat')).anchor,'repeat');
});

test('Disclosure captions and hidden content are searchable without their HTML delimiters',async()=>{
  const text='<a id="method-tess"></a>\n## tessTesselate\n\n<details>\n<summary>Подробности из документации библиотеки</summary>\n\n`tessTesselate()` — контуры. `tess` — pointer на object тесселятора.\n\n</details>\n';
  const doc=markdownDocument('docs/tess.ru.md',text);
  assert(doc.text.includes('Подробности из документации библиотеки'));
  assert(doc.text.includes('tess — pointer на object тесселятора.'));
  assert(!doc.text.includes('<details>'));
  assert(!doc.text.includes('<summary>'));
  assert(!doc.text.includes('</details>'));
  assert.equal((await searchDocument(doc,'pointer на object')).anchor,'method-tess');
  const literal=markdownDocument('docs/literal.md','```html\n<details><summary>Literal example</summary></details>\n```\n');
  assert(literal.text.includes('<details><summary>Literal example</summary></details>'));
});

test('Indexed real miniaudio tables follow the reader token rule; fenced pipe rows stay literal',async()=>{
  const require=createRequire(import.meta.url);
  const MarkdownIt=require('../../html/vendor/markdown-it.min.js');
  const reader=await readFile(new URL('../../html/reader.js',import.meta.url),'utf8');
  const begin=reader.indexOf('  function installBorderedTables('),end=reader.indexOf('  const md =',begin);
  assert(begin>=0&&end>begin);
  const install=runInNewContext(reader.slice(begin,end)+'\ninstallBorderedTables;');
  for(const suffix of ['', '.ru']){
    const text=await readFile(new URL('../../docs/core_catalog/bindings/help/media_miniaudio'+suffix+'.md',import.meta.url),'utf8');
    const standard=new MarkdownIt({html:false}),viewer=new MarkdownIt({html:false});install(viewer);
    const borderTokens=parser=>parser.parse(text,{}).filter(token=>token.type==='inline'&&/^\s*\|[-|: ]+\|\s*$/.test(token.content));
    assert(borderTokens(standard).length>0,'Real source must contain the API-comment border regression');
    const expected=borderTokens(viewer).map(token=>token.content);
    const indexed=markdownDocument('docs/test.md',text).text.split('\n').filter(line=>/^\s*\|[-|: ]+\|\s*$/.test(line));
    assert.deepEqual(indexed,expected);
  }
  const literal='```text\n|-------|-------|\n```\n';
  assert(markdownDocument('docs/literal.md',literal).text.includes('|-------|-------|'));
});

test('Result links preserve indexed language and never mistake Markdown source lines for viewer rows',()=>{
  const htmlDir=new URL('https://example.test/LMX/html/');
  const md=resultUrl({path:'docs/core_catalog/bindings/help/test.md',kind:'markdown',language:'en',anchor:'method-x'},'foo & bar',{htmlDir,language:'ru'});
  assert.equal(md.searchParams.get('lang'),'en');assert.equal(md.hash,'#method-x');assert.equal(md.searchParams.get('find'),'foo & bar');
  const raw=resultUrl({path:'examples/demo.lmx',kind:'source',line:17},'call',{htmlDir,language:'ru'});
  assert.equal(raw.searchParams.get('doc'),'examples/demo.lmx');assert.equal(raw.hash,'#line-17');assert.equal(raw.searchParams.get('lang'),'ru');
  assert.throws(()=>resultUrl({path:'../secret',kind:'source',line:1},'x',{htmlDir}));
  const page=searchPageUrl(' \u041f\u0440\u0438\u0432\u0435\u0442 ',{htmlDir,language:'ru'});
  assert.equal(page.searchParams.get('doc'),'search');assert.equal(page.searchParams.get('q'),'Привет');
});

test('Compressed parts verify both stored bytes and transparently decoded HTTP responses',async()=>{
  const raw=Buffer.from('{"value":"Привет"}\n'), packed=gzipSync(raw);
  const sha=value=>createHash('sha256').update(value).digest('hex');
  const metadata={sha256:sha(packed),raw_sha256:sha(raw)};
  assert.deepEqual(await readPackedJSON('unused',metadata,undefined,async()=>new Response(packed)),{value:'Привет'});
  assert.deepEqual(await readPackedJSON('unused',metadata,undefined,async()=>new Response(raw)),{value:'Привет'});
  await assert.rejects(readPackedJSON('unused',metadata,undefined,async()=>new Response('{}')),/checksum/);
});

test('Index replay is deterministic; input-only checks and incremental buckets preserve unrelated files',async()=>{
  const root=await mkdtemp(join(tmpdir(),'lmx-search-test-'));
  try{
    await mkdir(join(root,'html'),{recursive:true});await mkdir(join(root,'docs/core_catalog/bindings'),{recursive:true});
    await writeFile(join(root,'html/a.en.md'),'# Title\n\n**bodyOnlyNeedle**\n');
    await writeFile(join(root,'docs/example.c'),'int body_only_42(void) {return 42;}\r\n');
    await writeFile(join(root,'policy.json'),'{"publication":"first"}');
    const output=join(root,'html/search-index');
    const settings={root,output,paths:['html/a.en.md','docs/example.c'],controls:['policy.json'],producers:[],buckets:4};
    const first=await buildIndex(settings);assert.equal(first.documents,2);
    assert.equal((await checkIndex(settings)).result,'PASS');
    const unsupported={...settings,paths:[...settings.paths,'docs/unopened.unsupported-format']};
    await assert.rejects(buildIndex(unsupported),/no reader route: docs\/unopened.unsupported-format/);
    await assert.rejects(checkIndex(unsupported),/no reader route: docs\/unopened.unsupported-format/);
    const before=await readFile(join(output,'manifest.json'));
    const replay=await buildIndex(settings);assert.equal(replay.reused_shards,4);assert.deepEqual(replay.written,[]);
    assert.deepEqual(await readFile(join(output,'manifest.json')),before);
    await writeFile(join(root,'policy.json'),'{"publication":"second"}');
    await assert.rejects(checkIndex(settings),/policy.json/);
    const policyChanged=await buildIndex(settings);assert.equal(policyChanged.reused_shards,4);
    assert.deepEqual(policyChanged.removed,[]);assert.equal((await checkIndex(settings)).result,'PASS');
    const unrelated='shard-'+'f'.repeat(64)+'.json.gz';await writeFile(join(output,unrelated),'do not remove');
    await writeFile(join(root,'docs/example.c'),'int changed_body(void) {return 7;}\n');
    await assert.rejects(checkIndex(settings),/stale/);
    const changed=await buildIndex(settings);assert.equal(changed.reused_shards,3);assert.equal(changed.removed.length,2);
    assert.equal(await readFile(join(output,unrelated),'utf8'),'do not remove');
    assert.equal((await checkIndex(settings)).result,'PASS');
    await writeFile(join(root,'html/b.ru.md'),'# Заголовок\n\nДругой текст\n');
    await assert.rejects(checkIndex(settings),/inventory/);
    await assert.rejects(checkIndex({...settings,paths:[...settings.paths,'html/b.ru.md']}),/inventory/);
    const final=await buildIndex({...settings,paths:[...settings.paths,'html/b.ru.md']});assert.equal(final.documents,3);
    assert((await readdir(output)).includes(unrelated));
    await writeFile(join(root,'transform.mjs'),'// extraction version 1');
    const extraction={...settings,paths:[...settings.paths,'html/b.ru.md'],producers:['transform.mjs']};
    assert.equal((await buildIndex(extraction)).reused_shards,0);
    await writeFile(join(root,'transform.mjs'),'// extraction version 2');
    await assert.rejects(checkIndex(extraction),/transform.mjs/);
    assert.equal((await buildIndex(extraction)).reused_shards,0,'Changed extraction code must not inherit old producer evidence');
  }finally{await rm(root,{recursive:true,force:true});}
});

test('Generated catalog documents and inventory come from the stage, controls from the checkout', async()=>{
  const dir=await mkdtemp(join(tmpdir(),'lmx-search-stage-'));
  try{
    const root=join(dir,'stage'),controlRoot=join(dir,'checkout'),output=join(root,'html/search-index');
    const catalog='docs/core_catalog/bindings',doc=catalog+'/generated.md';
    for(const base of [root,controlRoot]) await mkdir(join(base,catalog),{recursive:true});
    await writeFile(join(root,doc),'# Published catalog\n');
    await writeFile(join(controlRoot,doc),'# Old catalog\n');
    await writeFile(join(controlRoot,'policy.json'),'{}');
    await writeFile(join(controlRoot,'transform.mjs'),'// v1');
    const inputs={paths:[doc],inventoryDirectories:[catalog],controls:['policy.json'],producers:['transform.mjs'],buckets:1};
    const settings={root,controlRoot,output,...inputs};
    const inputFile=join(dir,'inputs.json');
    await writeFile(inputFile,JSON.stringify(inputs));
    const script=fileURLToPath(new URL('../../tools/build_site_search.mjs',import.meta.url));
    const cli=(...args)=>JSON.parse(execFileSync(process.execPath,
      [script,'--root',root,'--control-root',controlRoot,'--inputs',inputFile,...args],{encoding:'utf8'}));
    const first=cli();
    assert.equal(cli('--check').manifest_sha256,first.manifest_sha256);
    const manifest=JSON.parse(await readFile(join(output,'manifest.json')));
    const shard=JSON.parse(gunzipSync(await readFile(join(output,manifest.shards[0].path))));
    assert.equal(shard.documents[0].title,'Published catalog');
    await writeFile(join(controlRoot,catalog,'unpublished.md'),'# Draft');
    assert.equal((await checkIndex(settings)).result,'PASS');
    await writeFile(join(root,doc),'# New catalog\n');
    await assert.rejects(checkIndex(settings),/generated\.md/);
    assert.equal((await buildIndex(settings)).reused_shards,0);
    await writeFile(join(controlRoot,'transform.mjs'),'// v2');
    await assert.rejects(checkIndex(settings),/transform\.mjs/);
    assert.equal((await buildIndex(settings)).reused_shards,0);
    await writeFile(join(root,catalog,'another.md'),'# Another');
    await assert.rejects(checkIndex(settings),/publication file inventory/);
  }finally{await rm(dir,{recursive:true,force:true});}
});

function domFixture() {
  class Element {
    constructor(tag) {this.tagName=tag;this.childNodes=[];this.dataset={};this.handlers={};this.attributes={};this.hidden=false;}
    append(...items) {for(const item of items) this.childNodes.push(...(item?.tagName==='#fragment'?item.childNodes:[item]));}
    replaceChildren(...items) {this.childNodes=[];this.append(...items);}
    set textContent(value) {this.childNodes=[String(value)];}
    get textContent() {return this.childNodes.map(item=>typeof item==='string'?item:item.textContent).join('');}
    set innerHTML(_) {throw new Error('Search must never insert HTML');}
    setAttribute(name,value) {this.attributes[name]=value;}
    addEventListener(name,callback) {this.handlers[name]=callback;}
    click() {this.handlers.click?.();}
  }
  const oldDocument=globalThis.document,oldWindow=globalThis.window;
  globalThis.document={createElement:tag=>new Element(tag),createDocumentFragment:()=>new Element('#fragment')};
  globalThis.window={addEventListener(){},removeEventListener(){}};
  const container=new Element('main'),workers=[];
  const workerFactory=url=>{
    const worker={url,requests:[],terminated:false,postMessage(value){this.requests.push(value);},terminate(){this.terminated=true;},
      emit(message){this.onmessage?.({data:{id:this.requests[0].id,...message}});}};
    workers.push(worker);return worker;
  };
  const find=(key,node=container)=>{if(Object.hasOwn(node.dataset||{},key))return node;for(const child of node.childNodes||[])if(typeof child!=='string'){const found=find(key,child);if(found)return found;}};
  return {container,workers,workerFactory,find,restore(){globalThis.document=oldDocument;globalThis.window=oldWindow;}};
}

test('A validated shown limit restores results beyond the first page and reports user expansion',async()=>{
  for(const value of [null,'',0,49,51,'00100','1e2',-50,'x','9007199254741000']) assert.equal(shownResultLimit(value),50);
  assert.equal(shownResultLimit('100'),100);assert.equal(shownResultLimit(150),150);
  const f=domFixture();
  try{
    const htmlDir=new URL('https://example.test/LMX/html/'),limits=[];
    const emit=worker=>{
      worker.emit({type:'manifest',coverage:{documents:70}});
      for(let index=0;index<70;index++)worker.emit({type:'result',result:{path:'docs/result-'+index+'.md',title:'Result '+index,
        kind:'markdown',anchor:'actual',matches:1,before:'',match:'needle',after:''}});
      worker.emit({type:'complete'});
    };
    const restored=mountSiteSearch({...f,query:'needle',htmlDir,initialLimit:'100',onLimitChange:limit=>limits.push(limit)});
    emit(f.workers[0]);await restored.finished;
    assert.equal(f.find('siteSearchResults').childNodes.length,70);assert.deepEqual(limits,[]);
    const first=mountSiteSearch({...f,query:'needle',htmlDir,initialLimit:'51',onLimitChange:limit=>limits.push(limit)});
    emit(f.workers[1]);await first.finished;
    assert.equal(f.find('siteSearchResults').childNodes.length,50);
    f.find('siteSearchMore').click();
    assert.equal(f.find('siteSearchResults').childNodes.length,70);assert.deepEqual(limits,[100]);
  }finally{f.restore();}
});

test('Empty search does not start a worker; safe result text and pagination remain literal',async()=>{
  const f=domFixture();
  try{
    const htmlDir=new URL('https://example.test/LMX/html/');
    const empty=mountSiteSearch({...f,query:'  ',language:'ru',htmlDir});
    assert.equal((await empty.finished).state,'empty');assert.equal(f.workers.length,0);
    const active=mountSiteSearch({...f,query:'needle',language:'ru',htmlDir});
    const worker=f.workers[0];worker.emit({type:'manifest',coverage:{documents:55,excluded_files:2}});
    for(let index=0;index<55;index++)worker.emit({type:'result',result:{path:'html/example.en.md',title:'<img onerror=evil()>',language:'en',kind:'markdown',anchor:'real',matches:1,before:'<script>',match:'needle',after:'</script>'}});
    const results=f.find('siteSearchResults');assert.equal(results.childNodes.length,50);
    assert.equal(results.childNodes[0].childNodes[0].textContent,'<img onerror=evil()>');
    assert.equal(new URL(results.childNodes[0].childNodes[0].href).searchParams.get('lang'),'en');
    f.find('siteSearchMore').click();assert.equal(results.childNodes.length,55);
    worker.emit({type:'complete'});assert.equal((await active.finished).state,'complete');assert(worker.terminated);
  }finally{f.restore();}
});

test('Cancellation and newer mounts ignore late results; failure and zero results are distinct',async()=>{
  const f=domFixture();
  try{
    const htmlDir=new URL('https://example.test/LMX/html/');
    const first=mountSiteSearch({...f,query:'old',htmlDir});
    const old=f.workers[0];f.find('siteSearchCancel').click();
    assert.equal((await first.finished).state,'cancelled');assert(old.terminated);
    old.emit({type:'complete'});assert.equal(f.find('siteSearchStatus').dataset.state,'cancelled');
    const second=mountSiteSearch({...f,query:'new',htmlDir});
    f.workers[1].emit({type:'complete',id:old.requests[0].id});assert.equal(f.find('siteSearchStatus').dataset.state,'loading');
    f.workers[1].emit({type:'complete'});await second.finished;assert.equal(f.find('siteSearchStatus').dataset.state,'none');
    const failed=mountSiteSearch({...f,query:'bad',htmlDir});
    f.workers[2].emit({type:'error',message:'<script>bad</script>'});
    assert.equal((await failed.finished).state,'error');assert.equal(f.find('siteSearchStatus').dataset.state,'error');
    assert(f.find('siteSearchStatus').textContent.includes('<script>bad</script>'));
  }finally{f.restore();}
});
