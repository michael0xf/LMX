import test from 'node:test';
import assert from 'node:assert/strict';
import {NAVIGATION_TRAIL_PARAM, MAX_TRAIL_LENGTH, NavigationTrailError,
  canonicalViewerReference, readNavigationTrail, withNavigationTrail, ancestorLinks, projectDocumentsLink,
  initializeCurrentArrival, currentPageLink} from '../../html/navigation-trail.mjs';

const htmlDir = new URL('https://example.test/LMX/html/');
const options = {htmlDir,patternDocuments:new Set(['Bridge.md'])};
const A = 'https://example.test/LMX/html/operators.html?lang=ru';
const B = 'https://example.test/LMX/html/read.html?doc=operators/math.ru.md&lang=ru';
const C = 'https://example.test/LMX/html/read.html?doc=third_party/lib/file.c&lang=ru';
const encode = tuples => Buffer.from(JSON.stringify(tuples)).toString('base64url');
const payload = (url,tuples) => {const value=new URL(url);value.searchParams.set('trail',encode(tuples));return value.href;};
const move = (from,to,title,positionHash='#page-2-line-30',extra={}) => withNavigationTrail(to,
  {...options,currentUrl:from,title,positionHash,...extra});

test('A → B → C → B returns the prefix BEFORE B and its exact saved position',()=>{
  const b=move(A,B,'Операторы языка','#page-8-line-111');
  const c=move(b,C,'Математика','#page-17-line-209');
  assert.deepEqual(readNavigationTrail(c,options).map(entry=>entry.title),['Операторы языка','Математика']);
  const links=ancestorLinks(c,options);
  assert.equal(new URL(links[1].href).hash,'#page-17-line-209');
  const returned=move(c,links[1].href,'file.c','#line-50');
  assert.deepEqual(readNavigationTrail(returned,options).map(entry=>entry.title),['Операторы языка']);
  assert.equal(new URL(returned).hash,'#page-17-line-209');
  const index=move(returned,ancestorLinks(returned,options)[0].href,'Математика');
  assert.deepEqual(readNavigationTrail(index,options),[]);
  assert.equal(new URL(index).hash,'#page-8-line-111');
});

test('A → B → A cuts the cycle; same-document language/find/hash navigation does not append self',()=>{
  const b=move(A,B,'Index');
  const index=move(b,A+'#theme-media','Math');
  assert.deepEqual(readNavigationTrail(index,options),[]);assert.equal(new URL(index).hash,'#theme-media');
  const english=move(b,B.replace(/\.ru\.md/,'\.en.md').replace('lang=ru','lang=en')+'&find=needle#real','Math');
  assert.equal(readNavigationTrail(english,options).length,1);
  assert.equal(new URL(english).searchParams.get('find'),'needle');
  assert.equal(new URL(ancestorLinks(english,options)[0].href).searchParams.get('lang'),'ru');
});

test('The index is the only fixed entry for current and legacy document links',()=>{
  const b=move(A,B,'Index');
  for(const target of ['https://example.test/LMX/', 'https://example.test/LMX/index.html?lang=ru',
    'https://example.test/LMX/html/', 'https://example.test/LMX/html/index.html?lang=en',
    'https://example.test/LMX/html/read.html?doc=index&lang=ru',
    'https://example.test/LMX/html/read.html?doc=intro&lang=ru',
    'https://example.test/LMX/html/read.html?doc=html/index.ru.md&lang=ru',
    'https://example.test/LMX/html/introduction.html?lang=en', 'https://example.test/LMX/html/catalog.html?lang=ru',
    'https://example.test/LMX/html/read.html?doc=introduction&lang=ru',
    'https://example.test/LMX/html/read.html?doc=introduction.ru.md&lang=ru',
    'https://example.test/LMX/html/read.html?doc=html/introduction.en.md&lang=en',
    'https://example.test/LMX/html/read.html?doc=catalog&lang=en',
    'https://example.test/LMX/html/read.html?doc=html/catalog.ru.md&lang=ru']){
    assert.equal(currentPageLink(target,options),null);
    const root=move(b,target,'Math');assert.equal(new URL(root).searchParams.has('trail'),false);
    assert.equal(new URL(root).pathname,'/LMX/html/index.html');
    assert.equal(currentPageLink(root,options),null);
    const departure=move(root,B,'Root');
    assert.equal(readNavigationTrail(departure,options).length,1);
    assert.deepEqual(ancestorLinks(departure,options),[]);
    assert.equal(new URL(move(b+'&trail=malformed',target,'Math')).searchParams.has('trail'),false);
  }
  const explicit=move(b,'https://example.test/LMX/html/catalog.html?lang=en&find=needle#theme-media','Math');
  assert.equal(new URL(explicit).pathname,'/LMX/html/index.html');
  assert.equal(new URL(explicit).hash,'#theme-media');assert.equal(new URL(explicit).searchParams.get('find'),'needle');
});

test('The fixed project link restores the hidden index edition/position across chains and cycles',()=>{
  const intro='https://example.test/LMX/html/index.html?lang=ru';
  const a=move(intro,A,'Документы проекта LMX','#page-9-line-70');
  const b=move(a,B,'Операторы','#page-3-line-20');
  const c=move(b,C,'Математика','#page-7-line-90');
  assert.deepEqual(readNavigationTrail(c,options).map(entry=>entry.fixedRoot),[true,false,false]);
  assert.deepEqual(ancestorLinks(c,options).map(entry=>entry.title),['Операторы','Математика']);
  const fixed=projectDocumentsLink(c,{...options,language:'en'});
  assert.equal(fixed,intro+'#page-9-line-70');assert.equal(new URL(fixed).searchParams.has('trail'),false);
  const clipped=move(c,ancestorLinks(c,options)[0].href,'file.c');
  assert.equal(readNavigationTrail(clipped,options).length,1);
  assert.equal(projectDocumentsLink(clipped,options),fixed);
  const returned=move(c,fixed,'file.c');
  assert.deepEqual(readNavigationTrail(returned,options),[]);
  assert.equal(projectDocumentsLink(returned,{...options,positionHash:'#page-12-line-99'}),intro+'#project-documents');
  for(const language of ['ru','en']){
    const current=initializeCurrentArrival(intro.replace('lang=ru','lang='+language),
      {...options,title:language==='ru'?'Введение':'Introduction',initialHash:'#page-4-line-22'});
    const fixedHere=new URL(projectDocumentsLink(current,{...options,positionHash:'#page-12-line-99'}));
    assert.equal(fixedHere.hash,'#project-documents');assert.equal(fixedHere.searchParams.get('lang'),language);
    assert.equal(currentPageLink(current,options),null);
  }
  const renewed=move(returned,B,'Документы проекта LMX','#page-12-line-99');
  assert.equal(projectDocumentsLink(renewed,options),intro+'#page-12-line-99');
  assert.equal(projectDocumentsLink(B,options),intro+'#project-documents');
  assert.throws(()=>readNavigationTrail(payload(C,[['html/operators.html?lang=ru','page-1','Operators'],
    ['html/introduction.html?lang=ru','page-2','Introduction']]),options),NavigationTrailError);
});

test('Actual entry aliases and reader language pairs share identity without merging unsuffixed documents',()=>{
  const identity=url=>canonicalViewerReference(url,options)?.identity;
  for (const name of ['language','commander','agents','microservice']) {
    const item='html/read.html?doc='+name+'&lang=ru';
    assert.equal(identity(item),'entry:'+name);
    assert.equal(identity('html/read.html?doc=html/'+name+'.en.md&lang=en'),identity(item));
    assert.equal(identity('html/read.html?doc='+name+'.ru.md&lang=ru'),identity(item));
    assert.equal(canonicalViewerReference(item,options).fixedRoot,false);
  }
  assert.equal(identity(A),identity('html/read.html?doc=operators&lang=en'));
  assert.equal(identity(A),identity('html/read.html?doc=html/operators.en.md&lang=en'));
  assert.equal(identity('html/read.html?doc=grammar&lang=ru'),identity('html/read.html?doc=docs/spec/LMX_grammar.en.md&lang=en'));
  assert.equal(identity('html/read.html?doc=docs/core_catalog/bindings/help/base_x.md&lang=en'),
    identity('html/read.html?doc=docs/core_catalog/bindings/help/base_x.ru.md&lang=ru'));
  assert.equal(identity('html/read.html?doc=docs/spec/patterns/Bridge.md&lang=ru'),
    identity('html/read.html?doc=docs/spec/patterns/Bridge.en.md&lang=en'));
  assert.equal(identity('html/read.html?doc=docs/spec/source-comparison.ru.md'),identity('html/read.html?doc=docs/spec/source-comparison.en.md'));
  assert.equal(identity('html/read.html?doc=docs/core_catalog/GROUPED_ADAPTERS.ru.md'),identity('html/read.html?doc=docs/core_catalog/GROUPED_ADAPTERS.en.md'));
  assert.notEqual(identity('html/read.html?doc=docs/arbitrary.ru.md'),identity('html/read.html?doc=docs/arbitrary.md'));
  assert.equal(canonicalViewerReference('html/read.html?doc=overview',options),null);
});

test('Pinned source refs are distinct and obey reader repo-root routing; raw/Git/external links are unchanged',()=>{
  const pinned=canonicalViewerReference('html/read.html?doc=operators/math.ru.md&ref=abc123&lang=ru',options);
  assert.equal(new URL(pinned.ref,'https://example.test/LMX/').searchParams.get('doc'),'operators/math.ru.md');
  assert.notEqual(pinned.identity,canonicalViewerReference(B,options).identity);
  const v1=C+'&ref='+ '1'.repeat(40),v2=C+'&ref='+ '2'.repeat(40);
  assert.equal(readNavigationTrail(move(v1,v2,'old source','#line-40'),options).length,1);
  const b=move(A,B,'Index');
  const c=move(b,C+'&ref=main#line-90','Math');
  assert.equal(new URL(c).searchParams.get('ref'),'main');assert.equal(new URL(c).hash,'#line-90');
  for(const href of ['#local',' #local','../third_party/lib/file.c#L2',
    'https://github.com/michael0xf/LMX/blob/main/file.c#L2','https://evil.test/LMX/html/read.html',
    'https://example.test/LMX-other/html/read.html','https://user@example.test/LMX/html/read.html',
    'javascript:alert(1)','data:text/html,hello']) assert.equal(move(b,href,'Math'),href);
});

test('Search query defines identity, while case/whitespace and edition changes do not append self',()=>{
  const first=move(A,'https://example.test/LMX/html/read.html?doc=search&q=Stroud&lang=ru','Index');
  const same=move(first,'https://example.test/LMX/html/read.html?doc=search&q=%20STROUD%20&lang=en','Search','#page-3');
  assert.equal(readNavigationTrail(same,options).length,1);
  const other=move(first,'https://example.test/LMX/html/read.html?doc=search&q=PCM&lang=ru','Search: Stroud','#page-3');
  const saved=ancestorLinks(other,options).at(-1);
  assert.equal(new URL(saved.href).searchParams.get('q'),'Stroud');assert.equal(new URL(saved.href).hash,'#page-3');
  const expanded=new URL(first);expanded.searchParams.set('shown','100');
  assert.equal(canonicalViewerReference(expanded,options).identity,canonicalViewerReference(first,options).identity);
  const deep=move(expanded,C,'Search: Stroud','#page-25');
  assert.equal(new URL(ancestorLinks(deep,options).at(-1).href).searchParams.get('shown'),'100');
  expanded.searchParams.set('shown','51');
  assert.equal(new URL(canonicalViewerReference(expanded,options).ref,htmlDir).searchParams.has('shown'),false);
});

test('Stored refs contain no embedded trail/find/hash; title is bounded plaintext with controls removed',()=>{
  const b=move(A,B,'<img src=x onerror=alert(1)>\0\u007f\nTitle','#page-4-line-20');
  const c=move(b+'&find=needle#page-99',C,'X'.repeat(400),'#line-88');
  const entries=readNavigationTrail(c,options);
  assert.equal(entries[0].title,'<img src=x onerror=alert(1)> Title');
  assert.equal([...entries[1].title].length,240);
  for(const entry of entries){assert(!entry.ref.includes('trail='));assert(!entry.ref.includes('arrival='));assert(!entry.ref.includes('find='));assert(!entry.ref.includes('#'));}
  const sanitized=payload(C,[['html/read.html?doc=grammar&lang=en&trail=ignored&operators-return=ignored&find=ignored#old','page-2','Grammar']]);
  assert.equal(readNavigationTrail(sanitized,options)[0].ref,'html/read.html?doc=grammar&lang=en');
});

test('Malformed context is reported without guessing ancestors; fixed roots remain an escape',()=>{
  for(const value of ['', '%%%','a','e30',encode([['https://evil.test/html/read.html','page-1','Bad']]),
    encode([['html/read.html?doc=grammar','page-0','Bad']]),
    encode([['html/read.html?doc=grammar','page-1','A'],['html/read.html?doc=grammar&lang=ru','page-2','B']])]){
    const url=new URL(B);url.searchParams.set('trail',value);
    assert.throws(()=>readNavigationTrail(url,options),NavigationTrailError);
    assert.throws(()=>move(url,C,'Math'),NavigationTrailError);
    assert(!new URL(move(url,'https://example.test/LMX/','Math')).searchParams.has('trail'));
  }
});

test('Deep valid chains are retained; excessive payloads fail explicitly rather than pruning',()=>{
  const tuples=Array.from({length:120},(_,index)=>['html/read.html?doc=docs/item_'+index+'.md&lang=en','line-1','Page '+index]);
  assert.equal(readNavigationTrail(payload(B,tuples),options).length,120);
  const tooLong=new URL(B);tooLong.searchParams.set('trail','a'.repeat(MAX_TRAIL_LENGTH+1));
  assert.throws(()=>readNavigationTrail(tooLong,options),/too long/);
});

test('Local/unaddressable views carry ancestors without appending an unrecoverable local file',()=>{
  const b=move(A,B,'Index');
  const local=new URL(b);local.searchParams.delete('doc');
  assert.equal(canonicalViewerReference(local,options),null);
  assert.equal(readNavigationTrail(move(local,C,'local.c','#line-70',{addressableCurrent:false}),options).length,1);
  assert.equal(readNavigationTrail(move(b,C,'local.c','#line-70',{addressableCurrent:false}),options).length,1);
});

test('Root-installed sites use relative canonical refs without cross-site context',()=>{
  const local={htmlDir:new URL('https://example.test/html/')};
  const from='https://example.test/html/operators.html?lang=en#line-60';
  const result=withNavigationTrail('read.html?doc=grammar&lang=en',{...local,currentUrl:from,title:'Operators'});
  const saved=new URL(ancestorLinks(result,local)[0].href);
  assert.equal(saved.pathname,'/html/operators.html');assert.equal(saved.searchParams.get('lang'),'en');assert.equal(saved.hash,'#line-60');
  assert.equal(currentPageLink(saved,local).title,'Operators');
});

test('The current link keeps its clicked label and arrival; deeper departure preserves the label but updates position',()=>{
  const b=move(A,B+'#page-3-line-21','Operators','#page-8-line-111',{destinationTitle:'Numbers and formulas'});
  const scrolled=new URL(b);scrolled.hash='page-24-line-209';
  const loaded=initializeCurrentArrival(scrolled,{...options,title:'Different document heading',initialHash:'#wrong'});
  const self=currentPageLink(loaded,options);
  assert.equal(self.title,'Numbers and formulas');assert.equal(new URL(self.href).hash,'#page-3-line-21');
  const c=move(loaded,C+'#line-40','Different heading','#page-24-line-209',{destinationTitle:'C implementation'});
  const entries=readNavigationTrail(c,options);
  assert.equal(entries.at(-1).title,'Numbers and formulas');assert.equal(entries.at(-1).position,'page-24-line-209');
  assert.equal(currentPageLink(c,options).title,'file.c');
  assert.equal(new URL(currentPageLink(c,options).href).hash,'#line-40');
  assert(entries.every(entry=>!entry.ref.includes('arrival=')&&!entry.ref.includes('trail=')));
  const returned=move(c,ancestorLinks(c,options).at(-1).href,'C implementation','#line-200',{destinationTitle:'Numbers and formulas'});
  assert.equal(readNavigationTrail(returned,options).length,1);
  assert.equal(currentPageLink(returned,options).title,'Numbers and formulas');
  assert.equal(new URL(currentPageLink(returned,options).href).hash,'#page-24-line-209');
});

test('Direct source entries persist the file name and original anchor across reload; source/self/edition routes keep it',()=>{
  const original=C+'&ref='+ 'a'.repeat(40)+'&find=needle#page-9-line-100';
  const loaded=initializeCurrentArrival(original,{...options,title:'native.c',initialHash:'#line-8'});
  assert.equal(new URL(loaded).hash,'#page-9-line-100');
  assert.equal(ancestorLinks(loaded,options).length,0);
  const reload=initializeCurrentArrival(loaded,{...options,title:'Other title',initialHash:'#page-9-line-100'});
  assert.equal(loaded,reload);
  const self=currentPageLink(reload,options);
  assert.equal(self.title,'file.c');assert.equal(new URL(self.href).hash,'#line-8');
  assert.equal(new URL(self.href).searchParams.get('ref'),'a'.repeat(40));
  assert.equal(new URL(self.href).searchParams.get('find'),'needle');
  const english=move(loaded,loaded.replace('lang=ru','lang=en'),'Ignored','#line-99',{destinationTitle:'EN'});
  assert.equal(currentPageLink(english,options).title,'file.c');
  assert.equal(new URL(currentPageLink(english,options).href).hash,'#line-8');
  const intro=initializeCurrentArrival('https://example.test/LMX/html/introduction.html?lang=ru',
    {...options,title:'Введение',initialHash:'#page-2-line-10'});
  assert.equal(currentPageLink(intro,options),null);
  assert.equal(currentPageLink(loaded,{...options,addressableCurrent:false}),null);
});

test('Missing click labels wait for the loaded title; malformed arrival descriptors cannot become current links',()=>{
  const b=move(A,B,'Operators','#page-4',{destinationTitle:' \0 '});
  assert.equal(new URL(b).searchParams.has('arrival'),false);
  assert.equal(currentPageLink(initializeCurrentArrival(b,{...options,title:'Loaded title',initialHash:''}),options).title,'Loaded title');
  for(const value of ['', '%%%',encode(['Title','#line-3']),encode(['Title','page-0']),encode(['Bad\0title','line-3']),encode(['Title','line-3','extra'])]){
    const bad=new URL(B);bad.searchParams.set('arrival',value);
    assert.throws(()=>initializeCurrentArrival(bad,{...options,title:'Fallback'}),NavigationTrailError);
    assert.throws(()=>currentPageLink(bad,options),NavigationTrailError);
    assert.throws(()=>move(bad,C,'Fallback'),NavigationTrailError);
    assert.equal(new URL(move(bad,'https://example.test/LMX/html/introduction.html','Fallback')).pathname,'/LMX/html/index.html');
  }
});

test('A shared legacy route becomes readable without changing captions, editions or saved positions',()=>{
  const tuples = [
    ['html/introduction.html?lang=ru','page-2-line-26','Документы проекта LMX'],
    ['html/operators.html?lang=ru','page-3-line-50','Операторы языка'],
    ['html/read.html?doc=html%2Foperators%2Fgeo-tessellation.ru.md&lang=ru','page-2-line-23','Разбиение геометрических фигур'],
    ['html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhelp%2Ftext_hash_extra_libtess2.ru.md&lang=ru','page-1-line-16','Полная справка'],
  ];
  const old = new URL(payload('https://example.test/LMX/html/read.html?doc=docs%2Fcore_catalog%2Ftypes%2FREADME.ru.md&lang=ru',tuples));
  old.searchParams.set('arrival',encode(['Типы аргументов и код их реализации','type-registry']));
  old.hash = 'page-1-line-11';
  const compact = initializeCurrentArrival(old,{...options,title:'Loaded heading',initialHash:'#ignored'});
  assert(compact.length < old.href.length * 0.6, `${compact.length} vs ${old.href.length}`);
  assert.match(new URL(compact).searchParams.get('trail'),/^v2:/);
  assert.match(new URL(compact).searchParams.get('arrival'),/^v2:/);
  assert.match(compact,/geo-tessellation/);
  assert.match(compact,/libtess2/);
  assert(!compact.includes('%3B') && !compact.includes('%7C'),'Tuple separators remain readable');
  assert.deepEqual(readNavigationTrail(compact,options),readNavigationTrail(old,options));
  assert.deepEqual(ancestorLinks(compact,options),ancestorLinks(old,options));
  assert.deepEqual(currentPageLink(compact,options),currentPageLink(old,options));
  assert.equal(projectDocumentsLink(compact,options),projectDocumentsLink(old,options));
  assert.equal(new URL(compact).hash,old.hash);
  assert.equal(initializeCurrentArrival(compact,{...options,title:'Another heading'}),compact);
  assert.equal(currentPageLink(compact,options).title,'Типы аргументов и код их реализации');
  assert.equal(new URL(currentPageLink(compact,options).href).hash,'#type-registry');
});

test('Compact links keep literal captions and query punctuation separate from routing syntax',()=>{
  const label = 'Ссылка ; | ~ @ = / & # %2F < > + 😀 crypto\\monocypher';
  const query = 'one&two#three%four=+five';
  const target = new URL(B);target.searchParams.set('find',query);target.hash='p3l50';
  const linked = move(A,target.href,'Операторы языка','#page-2-line-30',{destinationTitle:label});
  assert(linked.includes('Ссылка') && linked.includes('😀') && linked.includes('crypto\\monocypher'),
    'Generated hrefs retain printable captions before browser URL serialization');
  assert.equal(new URL(linked).searchParams.get('find'),query);
  assert.equal(new URL(linked).searchParams.getAll('arrival').length,1);
  const loaded = initializeCurrentArrival(linked,{...options,title:'Ignored'});
  const current = currentPageLink(loaded,options);
  assert.equal(current.title,label);
  assert.equal(new URL(current.href).hash,'#p3l50');
  assert.equal(new URL(current.href).searchParams.get('find'),query);
  const deeper = move(loaded,C,'Ignored','#line-57',{destinationTitle:'C source'});
  assert.equal(readNavigationTrail(deeper,options).at(-1).title,label);
  assert.equal(readNavigationTrail(deeper,options).at(-1).position,'line-57');
  const serialized = new URL(deeper).href;
  assert.equal(readNavigationTrail(serialized,options).at(-1).title,label);
  assert.equal(canonicalViewerReference('https://example.test/LMX/html\\read.html?doc=grammar',options),null);
});

test('The shared reading route compacts labels and keeps the exact LMX arrival and breadcrumb positions',()=>{
  const shared = 'https://example.test/LMX/html/read.html?doc=docs/core_catalog/bindings/crypto.lm2&lang=ru'
    + '&trail=v2:intro.ru;p3l40;@introduction.ru|source/html/reading/index.ru.md!ru;p3l45;=Занимательное+чтение'
    + '|source/html/reading/encryption.ru.md!ru;p4l96;=Как+encryption+и+authentication+защищают+сообщение'
    + '&arrival=v2:=crypto%5Cmonocypher%5Ccrypto_aead_lock;l26156#page-972-line-26156';
  const compact = initializeCurrentArrival(shared,{...options,title:'Ignored loaded title'});
  assert.match(compact,/trail=v2:intro\.ru;p3l40;@introduction\.ru\|reading\/index\.ru;p3l45\|reading\/encryption\.ru;p4l96/);
  assert(compact.includes('arrival=v2:=crypto.lm2;l26156'));
  assert(!/%(?:D0|D1|5C)/i.test(new URL(compact).href));
  assert.equal(new URL(compact).hash,'#page-972-line-26156');
  assert.deepEqual(readNavigationTrail(compact,options),readNavigationTrail(shared,options));
  assert.deepEqual(ancestorLinks(compact,options),ancestorLinks(shared,options));
  assert.equal(currentPageLink(compact,options).title,'crypto.lm2');
  assert.equal(new URL(currentPageLink(compact,options).href).hash,'#line-26156');
  assert.equal(initializeCurrentArrival(compact,{...options,title:'Another title'}),compact);
});

test('In-sentence links and old arrivals use the registered section caption in both editions',()=>{
  for (const [lang, doc, label, caption] of [
    ['ru','language','язык программирования','Язык LMX'],
    ['en','language','programming language','The LMX language'],
    ['ru','tools','встроенные приложения','LMX Tools'],
    ['ru','math','модели подсолнуха','LMX Math'],
  ]) {
    const home = new URL('index.html?lang='+lang,htmlDir);
    const dest = new URL('read.html?doc='+doc+'&lang='+lang,htmlDir);
    const link = move(home,dest,'Документы проекта LMX','#page-1-line-1',{destinationTitle:label});
    const old = new URL(link);
    old.searchParams.set('arrival','v2:='+label+';');
    const restored = initializeCurrentArrival(old,options);
    assert.equal(restored,link);
    assert.match(new URL(link).searchParams.get('arrival'),/^v2:@/);
    assert.equal(currentPageLink(link,options).title,caption);
    assert.equal(new URL(projectDocumentsLink(link,options)).hash,'#page-1-line-1');
    const file = move(link,'read.html?doc=docs/gui/math.lm2&lang='+lang+'#line-42',caption,'#line-8',{destinationTitle:'LMX Math'});
    assert.equal(currentPageLink(file,options).title,'math.lm2');
    assert.equal(new URL(currentPageLink(file,options).href).hash,'#line-42');
    assert.equal(ancestorLinks(file,options).at(-1).title,caption);
    assert.doesNotMatch(new URL(file).href,/%D[01]/i);
  }
});
