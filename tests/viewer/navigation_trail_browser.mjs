#!/usr/bin/env node
/** Real viewer ancestry, departure positions and asynchronous search restoration. */
import assert from 'node:assert/strict';
import {readFile,writeFile,mkdir,stat} from 'node:fs/promises';
import {createServer} from 'node:http';
import {createRequire} from 'node:module';
import {createHash} from 'node:crypto';
import {gzipSync} from 'node:zlib';
import {resolve,join,extname,sep} from 'node:path';
import {fileURLToPath} from 'node:url';
import {readNavigationTrail} from '../../html/navigation-trail.mjs';
import {SEARCH_FORMAT,NORMALIZATION,trigrams,normalizeText} from '../../html/site-search-core.mjs';

const project=fileURLToPath(new URL('../../',import.meta.url));
const option=(name,fallback)=>{const i=process.argv.indexOf(name);return i<0?fallback:process.argv[i+1];};
const sourceRoot=resolve(option('--site-root',project));
const engine=option('--browser','chromium');
const paginationOnly=process.argv.includes('--pagination-only');
const output=resolve(option('--output-dir','build2/viewer-v47-20261208/navigation'));
await mkdir(output,{recursive:true});
const require=createRequire(import.meta.url);
let playwright;
try{playwright=require('playwright');}catch{playwright=require(join(process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES,'playwright'));}
const sha=bytes=>createHash('sha256').update(bytes).digest('hex');
const inputs=['html/reader.js','html/navigation.js','html/navigation-trail.mjs','html/navigation-context-codec.mjs','html/reading-navigation-titles.mjs', 'html/markdown-details.mjs','html/viewer.css',
  'html/site-search.mjs','html/site-search-core.mjs','html/site-search-worker.mjs','html/source-links.mjs',
  'html/introduction.html','html/index.html','html/index.en.md','html/index.ru.md'];
const inputHashes=Object.fromEntries(await Promise.all(inputs.map(async path=>[path,sha(await readFile(join(sourceRoot,path)))])));
const mime={'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.json':'application/json',
  '.gz':'application/gzip','.css':'text/css','.svg':'image/svg+xml'};
let fixtureEnabled=false;
const fixtureFiles=new Map(),fixtureQuery='pagination_sentinel';
const fixtureDocuments=Array.from({length:70},(_,index)=>{
  const number=index+1,path='docs/ancestor-pagination-'+number+'.md',title='Page '+number;
  const padding=index===69?Array.from({length:24},(_,row)=>'A separate context paragraph '+row+'.').join('\n\n')+'\n\n':'';
  const body=padding+fixtureQuery+' in a controlled document.\n\n'+padding;
  fixtureFiles.set(path,Buffer.from('<a id="fixture-'+number+'"></a>\n\n# '+title+'\n\n'+body));
  return {path,title,kind:'markdown',language:'en',text:title+'\n'+body,sections:[[0,'fixture-'+number]]};
});
function packedFixture(prefix,value){
  const raw=Buffer.from(JSON.stringify(value)+'\n'),bytes=gzipSync(raw),path=prefix+'-'+sha(bytes)+'.json.gz';
  fixtureFiles.set('html/search-index/'+path,bytes);
  return {path,bytes:bytes.length,raw_bytes:raw.length,sha256:sha(bytes),raw_sha256:sha(raw)};
}
const fixtureShard=packedFixture('shard',{format:'lmx.site-search-shard.v1',bucket:0,documents:fixtureDocuments});
const fixtureRouting=packedFixture('routing',Object.fromEntries([...trigrams(normalizeText(fixtureDocuments.map(doc=>doc.text).join('\n')))].map(gram=>[gram,[0]])));
fixtureFiles.set('html/search-index/manifest.json',Buffer.from(JSON.stringify({format:SEARCH_FORMAT,normalization:NORMALIZATION,
  coverage:{documents:70},routing:fixtureRouting,shards:[{...fixtureShard,documents:70}]})));
const server=createServer(async(req,res)=>{
  try{
    const pathname=decodeURIComponent(new URL(req.url,'http://localhost').pathname);
    if(!pathname.startsWith('/LMX/')){res.writeHead(404).end();return;}
    const relative=pathname.slice(5),path=resolve(sourceRoot,relative);
    if(!path.startsWith(sourceRoot+sep)){res.writeHead(403).end();return;}
    const bytes=fixtureEnabled&&fixtureFiles.has(relative)?fixtureFiles.get(relative):await readFile(path);
    res.writeHead(200,{'Content-Type':(mime[extname(path)]||'text/plain')+'; charset=utf-8'}).end(bytes);
  }catch{res.writeHead(404).end();}
});
await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
const origin='http://127.0.0.1:'+server.address().port;
const htmlDir=new URL(origin+'/LMX/html/');
const checks=[],errors=[],indexAnchors=[];
let browser;
const ready=async page=>{await page.locator('.doc-page[aria-busy="false"]').waitFor();await page.waitForTimeout(180);};
const ancestors=page=>page.locator('.navigation-ancestor-link');
const currentLink=page=>page.locator('.navigation-current-link');
const linkTitle=async link=>(await link.textContent()).replace(/\s+/gu,' ').trim();
const searchReady=async page=>{
  await page.waitForFunction(()=>['complete','none','error'].includes(document.querySelector('[data-site-search-status]')?.dataset.state),null,{timeout:180000});
  assert.equal(await page.locator('[data-site-search-status]').getAttribute('data-state'),'complete');
  await page.waitForTimeout(220);
};
try{
  const launch={headless:true,...(engine==='chromium'?{args:['--no-sandbox']}:{})};
  const executable=engine==='chromium'?process.env.CHROMIUM_EXECUTABLE:process.env.FIREFOX_EXECUTABLE;
  if(executable)launch.executablePath=executable;
  browser=await playwright[engine].launch(launch);
  const context=await browser.newContext({viewport:{width:1100,height:420}});
  const page=await context.newPage();page.setDefaultTimeout(60000);
  page.on('pageerror',error=>errors.push(error.message));
  let savedIndexHash=null,searchPosition=null,searchReturn=null,indexPosition=null;
  if(!paginationOnly){
  const legacyTrail=[
    ['html/introduction.html?lang=ru','page-2-line-26','Документы проекта LMX'],
    ['html/operators.html?lang=ru','page-3-line-50','Операторы языка'],
    ['html/read.html?doc=html%2Foperators%2Fgeo-tessellation.ru.md&lang=ru','page-2-line-23','Разбиение геометрических фигур'],
    ['html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhelp%2Ftext_hash_extra_libtess2.ru.md&lang=ru','page-1-line-16','Полная справка'],
  ];
  const shared=new URL(origin+'/LMX/html/read.html?doc=docs%2Fcore_catalog%2Ftypes%2FREADME.ru.md&lang=ru#page-1-line-11');
  shared.searchParams.set('trail',Buffer.from(JSON.stringify(legacyTrail)).toString('base64url'));
  shared.searchParams.set('arrival',Buffer.from(JSON.stringify(['Типы аргументов и код их реализации','type-registry'])).toString('base64url'));
  await page.goto(shared.href);await ready(page);
  const compact=page.url();
  assert.match(new URL(compact).searchParams.get('trail'),/^v2:/);
  assert.match(new URL(compact).searchParams.get('arrival'),/^v2:/);
  assert(compact.length<shared.href.length*0.6,'Loading an old shared URL must compact its context');
  assert.deepEqual(await ancestors(page).allTextContents(),legacyTrail.slice(1).map(row=>row[2]));
  assert.equal(await linkTitle(currentLink(page)),'Типы аргументов и код их реализации');
  assert.equal(new URL(await currentLink(page).getAttribute('href')).hash,'#type-registry');
  const separate=await browser.newContext({viewport:{width:1100,height:420}});
  const sharedPage=await separate.newPage();await sharedPage.goto(compact);await ready(sharedPage);
  assert.deepEqual(await ancestors(sharedPage).allTextContents(),legacyTrail.slice(1).map(row=>row[2]));
  assert.equal(await linkTitle(currentLink(sharedPage)),'Типы аргументов и код их реализации');
  assert.equal(new URL(await ancestors(sharedPage).last().getAttribute('href')).hash,'#page-1-line-16');
  await separate.close();
  checks.push('Legacy shared context becomes a shorter readable URL and preserves every clicked caption and position in an empty browser context');
  await page.goto(origin+'/LMX/html/introduction.html?lang=ru#project-documents');await ready(page);
  assert.equal(new URL(page.url()).pathname,'/LMX/html/index.html');
  assert.equal(new URL(page.url()).searchParams.get('lang'),'ru');
  for(const language of ['en','ru']){
    await page.goto(origin+'/LMX/html/index.html?lang='+language);await ready(page);
    const first=await page.locator('.doc-page ol > li a').evaluateAll(links=>links.slice(0,4).map(a=>new URL(a.href).searchParams.get('doc')));
    assert.deepEqual(first,['language','commander','agents','microservice']);
    const arrival=new URL(page.url()).searchParams.get('arrival');
    assert(arrival,'The loaded index must exercise a URL with its arrival descriptor');
    for(let repeat=0;repeat<2;repeat++){
      await page.evaluate(()=>window.scrollTo(0,0));
      const fixed=page.locator('.project-documents-link');
      assert.equal(new URL(await fixed.getAttribute('href')).hash,'#project-documents');
      await fixed.click();await ready(page);
      const row=page.locator('.doc-page .line-row:has(#md-project-documents)');
      const listLine=Number(await row.getAttribute('data-line'));
      assert(listLine>1);
      assert.equal(await row.count(),1);
      const bounds=await row.boundingBox();
      const headerBottom=await page.locator('.toolbar-row').evaluate(element=>element.getBoundingClientRect().bottom);
      assert(bounds && bounds.y>=headerBottom-2 && bounds.y<headerBottom+12,
        language+' index click '+(repeat+1)+' must align the document list below the header');
      assert(bounds.y+bounds.height<=420,'Document list anchor remains visible');
      assert((await page.evaluate(()=>window.captureReaderPosition())).endsWith('-line-'+listLine));
      assert.equal(new URL(page.url()).searchParams.get('lang'),language);
      assert.equal(new URL(page.url()).searchParams.get('arrival'),arrival);
      assert.equal(await fixed.count(),1);assert.equal(await currentLink(page).count(),0);
      indexAnchors.push({language,repeat:repeat+1,row:listLine,top:bounds.y,height:bounds.height,headerBottom,
        text:await row.locator('.line-content').innerText()});
    }
  }
  assert.equal(await ancestors(page).count(),0);
  assert.equal(await currentLink(page).count(),0);
  assert.equal(await page.locator('.project-documents-link').count(),1);
  const landingLink=page.locator('.doc-page a[href*="operators.html"]').first();
  const [indexDeparture]=await Promise.all([
    landingLink.evaluate(link=>{
      link.scrollIntoView({block:'center'});
      const stale=new URL(location.href);stale.hash='page-1-line-1';history.replaceState(null,'',stale);
      link.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,button:0}));
      const href=link.href;link.click();return href;
    }),
    page.waitForURL(url=>url.pathname.endsWith('/operators.html')),
  ]);
  await ready(page);
  const landingTrail=readNavigationTrail(indexDeparture,{htmlDir});
  assert.equal(landingTrail.length,1);assert.equal(landingTrail[0].fixedRoot,true);
  assert.notEqual(landingTrail[0].position,'page-1-line-1');
  indexPosition='#'+landingTrail[0].position;
  assert.equal(await ancestors(page).count(),0);
  await page.locator('.doc-page a[href*="document-json.ru.md"]').first().click();await ready(page);
  assert.equal(await ancestors(page).count(),1);
  await page.locator('.language-switch a[lang="en"]').click();await ready(page);
  assert.equal(await ancestors(page).count(),1);
  await page.reload();await ready(page);
  const indexReturn=new URL(await page.locator('.project-documents-link').getAttribute('href'));
  assert.equal(indexReturn.pathname,'/LMX/html/index.html');
  assert.equal(indexReturn.searchParams.get('lang'),'ru');
  assert.equal(indexReturn.hash,indexPosition);assert.equal(indexReturn.searchParams.has('trail'),false);
  await page.locator('.project-documents-link').click();await ready(page);
  assert.equal(new URL(page.url()).pathname,'/LMX/html/index.html');
  assert.equal(new URL(page.url()).hash,indexPosition);
  assert.equal(await page.evaluate(()=>window.captureReaderPosition()),indexPosition);
  assert.equal(await ancestors(page).count(),0);
  assert.equal(await currentLink(page).count(),0);
  assert.equal(new URL(page.url()).searchParams.has('trail'),false);
  checks.push('On the index the fixed link repeatedly aligns the document list in RU/EN despite arrival context, without a duplicate current link; from a deeper route it restores the hidden RU departure position after an edition change and reload');

  await page.goto(origin+'/LMX/html/operators.html?lang=ru');await ready(page);
  assert.equal(await ancestors(page).count(),0);
  const indexLink=page.locator('.doc-page a[href*="document-json.ru.md"]').first();
  const detailTitle=await linkTitle(indexLink);
  const detailArrival=new URL(await indexLink.getAttribute('href'),page.url()).hash;
  const [capturedHref]=await Promise.all([
    indexLink.evaluate(link=>{
      link.scrollIntoView({block:'center'});
      // A bookmark restores the top of a row. Align it before comparing screen
      // numbers, since a wrapped paragraph can straddle a screen boundary.
      const line=window.captureReaderPosition().split('-line-')[1];
      const row=document.querySelector('.doc-page .line-row[data-line="'+line+'"]');
      const toolbar=document.querySelector('.toolbar-row').getBoundingClientRect();
      window.scrollBy(0,row.getBoundingClientRect().top-toolbar.bottom-3);
      const stale=new URL(location.href);stale.hash='page-1-line-1';history.replaceState(null,'',stale);
      link.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,button:0}));
      const href=link.href;link.click();return href;
    }),
    page.waitForURL(url=>url.searchParams.get('doc')==='operators/document-json.ru.md'),
  ]);
  await ready(page);
  const initial=readNavigationTrail(capturedHref,{htmlDir});
  assert.equal(initial.length,1);assert.notEqual(initial[0].position,'page-1-line-1');
  assert.equal(await ancestors(page).count(),1);
  assert.equal(await linkTitle(currentLink(page)),detailTitle);
  assert.equal(new URL(await currentLink(page).getAttribute('href')).hash,detailArrival);
  savedIndexHash='#'+initial[0].position;
  checks.push('Index departure captures the real current position before the 120ms scroll debounce');

  const otherTab=await context.newPage();
  await otherTab.goto(page.url());await ready(otherTab);assert.equal(await ancestors(otherTab).count(),1);
  await otherTab.reload();await ready(otherTab);assert.equal(await ancestors(otherTab).count(),1);
  assert.equal(await linkTitle(currentLink(otherTab)),detailTitle);
  assert.equal(new URL(await currentLink(otherTab).getAttribute('href')).hash,detailArrival);
  await otherTab.close();
  await page.locator('.language-switch a[lang="en"]').click();await ready(page);
  assert.equal(await ancestors(page).count(),1);
  assert.equal(await linkTitle(currentLink(page)),detailTitle);
  assert.equal(new URL(await ancestors(page).first().getAttribute('href')).searchParams.get('lang'),'ru');
  checks.push('A new tab and reload retain their URL trail; changing edition does not add the current page');

  const sourceLink=page.locator('.doc-page a[href*="vendor%2Fjansson%2Fsrc%2Fload.c"]').first();
  await sourceLink.scrollIntoViewIfNeeded();
  assert.equal(new URL(await currentLink(page).getAttribute('href')).hash,detailArrival);
  await currentLink(page).click();await ready(page);
  assert.equal(await ancestors(page).count(),1);
  assert.equal(await linkTitle(currentLink(page)),detailTitle);
  assert.equal(new URL(await currentLink(page).getAttribute('href')).hash,detailArrival);
  assert.match(await page.evaluate(()=>window.captureReaderPosition()),/^#page-1(?:-line-1)?$/);
  await sourceLink.scrollIntoViewIfNeeded();
  const sourceTitle=await linkTitle(sourceLink);
  const sourceArrival=new URL(await sourceLink.getAttribute('href'),page.url()).hash;
  const detailDeparture=await page.evaluate(()=>window.captureReaderPosition());
  assert.notEqual(detailDeparture,detailArrival);
  await sourceLink.click();await ready(page);
  assert.equal(await ancestors(page).count(),2);
  assert.match(new URL(page.url()).searchParams.get('doc'),/vendor\/jansson\/src\/load\.c$/);
  const detailReturn=await ancestors(page).nth(1).getAttribute('href');
  assert.equal(await linkTitle(ancestors(page).nth(1)),detailTitle);
  assert.equal(new URL(detailReturn).hash,detailDeparture);
  assert.equal(await linkTitle(currentLink(page)),sourceTitle);
  assert.equal(new URL(await currentLink(page).getAttribute('href')).hash,sourceArrival);
  assert.equal(await page.locator('.navigation-ancestors > a').last().getAttribute('class'),'navigation-current-link');
  const git=page.locator('.github-source-link');
  if(await git.count()){
    const href=await git.first().getAttribute('href');
    if(href){assert.equal(new URL(href).origin,'https://github.com');assert.equal(new URL(href).searchParams.has('trail'),false);}
  }
  checks.push('The last document link retains the clicked label and original arrival after scroll/reload, returns there on click, and becomes a titled ancestor at its latest departure; raw source has its own current link before Git');
  const query='lmx_stroud_cn_geg_01_1';
  await page.locator('[data-find-input]').fill(query);await page.locator('[data-search-all]').click();
  await searchReady(page);assert.equal(await ancestors(page).count(),3);
  assert.equal(new URL(page.url()).searchParams.get('q'),query);
  const resultLinks=await page.locator('.site-search-result > a').evaluateAll(links=>links.map(link=>link.href));
  // The published corpus grows. The same results must return in the same order.
  const resultPaths=links=>links.map(href=>new URL(href).searchParams.get('doc'));
  const originalResults=resultPaths(resultLinks);
  assert(originalResults.length>=9 && originalResults.every(Boolean));
  assert.equal(new Set(originalResults).size,originalResults.length);
  let chosen=-1;
  for(let index=resultLinks.length-1;index>=0;index--){
    const doc=new URL(resultLinks[index]).searchParams.get('doc');
    if(doc&&(await stat(join(sourceRoot,doc))).size<1000000){chosen=index;break;}
  }
  assert(chosen>=0);
  const result=page.locator('.site-search-result > a').nth(chosen);
  await result.scrollIntoViewIfNeeded();
  searchPosition=await page.evaluate(()=>window.captureReaderPosition());
  assert(Number(/page-(\d+)/.exec(searchPosition)?.[1])>=2,'Search must be scrolled beyond its first screen');
  await result.click();await ready(page);
  assert.equal(await ancestors(page).count(),4);
  const searchAncestor=page.locator('.navigation-ancestor-link[href*="doc=search"]').first();
  searchReturn=await searchAncestor.getAttribute('href');
  assert.equal(new URL(searchReturn).hash,searchPosition);
  await searchAncestor.click();await searchReady(page);
  assert.equal(new URL(page.url()).searchParams.get('q'),query);
  assert.equal(await ancestors(page).count(),3);
  const restored=await page.locator('.site-search-result > a').evaluateAll(links=>links.map(link=>link.href));
  assert.deepEqual(resultPaths(restored),originalResults);
  assert.equal(await page.evaluate(()=>window.captureReaderPosition()),searchPosition);
  checks.push('Index → detail → actual C source → all search → result preserves every ancestor and restores search after its asynchronous results');

  const detailAncestor=ancestors(page).nth(1);
  assert.equal(new URL(await detailAncestor.getAttribute('href')).hash,new URL(detailReturn).hash);
  await detailAncestor.click();await ready(page);
  assert.equal(await ancestors(page).count(),1);
  assert.equal(new URL(page.url()).hash,new URL(detailReturn).hash);
  assert.equal(new URL(await ancestors(page).first().getAttribute('href')).hash,savedIndexHash);
  await ancestors(page).first().click();await ready(page);
  assert.equal(await ancestors(page).count(),0);
  assert.equal(new URL(page.url()).searchParams.get('lang'),'ru');
  assert.equal(new URL(page.url()).hash,savedIndexHash);
  checks.push('Returning to a middle ancestor removes it and all descendants; returning to the index restores its saved RU position');

  const bare=page.locator('.doc-page a[href="#theme-media"]').first();
  const bareHref=await bare.getAttribute('href');await bare.click();
  assert.equal(await bare.getAttribute('href'),bareHref);
  assert.equal(new URL(page.url()).searchParams.has('trail'),false);
  await page.goto(origin+'/LMX/html/read.html?doc=operators/document-json.en.md&lang=en');await ready(page);
  assert.equal(await ancestors(page).count(),0);
  assert.equal(await currentLink(page).count(),1);
  assert.equal(new URL(await currentLink(page).getAttribute('href')).hash,'');
  await page.goto(origin+'/LMX/html/read.html?doc=grammar&lang=en&trail=malformed');await ready(page);
  assert.equal(await ancestors(page).count(),0);
  assert.equal(await page.locator('.navigation-trail-error').count(),1);
  await page.locator('.project-documents-link').click();await ready(page);
  assert.equal(new URL(page.url()).pathname,'/LMX/html/index.html');
  assert.equal(new URL(page.url()).searchParams.has('trail'),false);
  assert.equal(await ancestors(page).count(),0);
  assert.equal(await currentLink(page).count(),0);
  await page.goto(origin+'/LMX/html/read.html?doc=catalog&lang=ru');await ready(page);
  assert.equal(await ancestors(page).count(),0);
  assert.equal(await currentLink(page).count(),0);
  assert.match(await page.locator('.doc-page').innerText(),/LMX Commander/);
  assert.equal(new URL(await page.locator('.project-documents-link').getAttribute('href')).pathname,'/LMX/html/index.html');
  checks.push('Bare anchors and direct entries invent no ancestors; malformed context is nonblocking, the project index clears it, and legacy bookmarks resolve to the index');
  }

  // A small controlled corpus exercises the real worker/reader beyond item50
  // without another scan of the site's 740MB source corpus.
  fixtureEnabled=true;
  await page.goto(origin+'/LMX/html/read.html?'+new URLSearchParams({doc:'search',q:fixtureQuery,lang:'en'}));
  await searchReady(page);
  assert.equal(await page.locator('.site-search-result').count(),50);
  await page.locator('[data-site-search-more]').click();
  assert.equal(await page.locator('.site-search-result').count(),70);
  assert.equal(new URL(page.url()).searchParams.get('shown'),'100');
  assert.equal(new URL(await currentLink(page).getAttribute('href')).searchParams.get('shown'),'100');
  assert.equal(new URL(await currentLink(page).getAttribute('href')).hash,'');
  const deepResult=page.locator('.site-search-result > a').last();
  await deepResult.scrollIntoViewIfNeeded();
  const expandedPosition=await page.evaluate(()=>window.captureReaderPosition());
  assert(Number(/page-(\d+)/.exec(expandedPosition)?.[1])>2);
  await deepResult.click();await ready(page);
  const matchingParagraph=page.locator('.doc-page .line-content').filter({hasText:fixtureQuery}).last();
  const visibleMatch=async()=>{
    const box=await matchingParagraph.boundingBox();
    const top=await page.locator('.toolbar-row').evaluate(element=>element.getBoundingClientRect().bottom);
    return !!box && box.y>=top-2 && box.y<420;
  };
  assert.equal(await visibleMatch(),true,'Search-result arrival must show its selected match below the heading');
  for(let repeat=0;repeat<2;repeat++){
    await page.evaluate(()=>window.scrollTo(0,0));
    await currentLink(page).click();await ready(page);
    assert.equal(await visibleMatch(),true,'Current self-return '+(repeat+1)+' must restore find= arrival; match '+
      JSON.stringify(await matchingParagraph.boundingBox())+'; hash '+new URL(page.url()).hash);
  }
  const expandedAncestor=page.locator('.navigation-ancestor-link[href*="doc=search"]').first();
  const expandedReturn=await expandedAncestor.getAttribute('href');
  assert.equal(new URL(expandedReturn).searchParams.get('shown'),'100');
  assert.equal(new URL(expandedReturn).hash,expandedPosition);
  await expandedAncestor.click();await searchReady(page);
  assert.equal(await page.locator('.site-search-result').count(),70);
  assert.equal(await page.evaluate(()=>window.captureReaderPosition()),expandedPosition);
  checks.push('After Show next50, result70 current-self restores its find match twice; Search ancestor restores all70 rows and the saved screen using the URL shown limit');

  for(const path of inputs)assert.equal(sha(await readFile(join(sourceRoot,path))),inputHashes[path],path+' changed during browser acceptance');
  assert.deepEqual(errors,[]);
  const report={result:'PASS',engine,browser:await browser.version(),sourceRoot,input_sha256:inputHashes,
    checks,indexAnchors,indexPosition,savedIndexHash,searchPosition,searchReturn:searchReturn?new URL(searchReturn).pathname+new URL(searchReturn).search+new URL(searchReturn).hash:null,
    pagination:{results:70,shown:100,position:expandedPosition,controlledCorpus:true},
    pageErrors:errors};
  await writeFile(join(output,engine+(paginationOnly?'-pagination':'')+'.json'),JSON.stringify(report,null,2)+'\n');
  console.log(JSON.stringify(report,null,2));
}finally{
  if(browser)await browser.close();
  await new Promise(resolve=>server.close(resolve));
}
