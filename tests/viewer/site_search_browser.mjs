#!/usr/bin/env node
/** Browser acceptance for the all search UI against the generated public index. */
import assert from 'node:assert/strict';
import {readFile, writeFile, mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {createRequire} from 'node:module';
import {randomUUID} from 'node:crypto';
import {resolve, join, extname, sep} from 'node:path';
import {fileURLToPath} from 'node:url';
import {resultUrl} from '../../html/site-search-core.mjs';

const project = fileURLToPath(new URL('../../', import.meta.url));
const require = createRequire(import.meta.url);
let playwright;
try { playwright = require('playwright'); }
catch { playwright = require(join(process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES, 'playwright')); }
const option = (name, fallback) => {
  const index = process.argv.indexOf(name);
  return index < 0 ? fallback : process.argv[index + 1];
};
const engine = option('--browser', 'chromium');
const output = resolve(option('--output-dir', 'build2/viewer-search-browser'));
assert.ok(['chromium', 'firefox'].includes(engine));
await mkdir(output, {recursive: true});
const mime = {'.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript',
  '.css': 'text/css', '.json': 'application/json', '.gz': 'application/gzip', '.svg': 'image/svg+xml'};
const requests = [];
const server = createServer(async (request, response) => {
  try {
    const pathname = decodeURIComponent(new URL(request.url, 'http://localhost').pathname);
    if (!pathname.startsWith('/LMX/')) { response.writeHead(404).end(); return; }
    const relative = pathname.slice('/LMX/'.length);
    const path = resolve(project, relative);
    if (!path.startsWith(project.endsWith(sep) ? project : project + sep)) { response.writeHead(403).end(); return; }
    requests.push(relative);
    const body = await readFile(path);
    response.writeHead(200, {'Content-Type': (mime[extname(path)] || 'text/plain') + '; charset=utf-8'});
    response.end(body);
  } catch { response.writeHead(404).end(); }
});
await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
const origin = 'http://127.0.0.1:' + server.address().port;
const reader = (doc, query = '', language = 'ru', fragment = '') => origin + '/LMX/html/read.html?'
  + new URLSearchParams({doc, ...(doc === 'search' ? {q: query} : {}), lang: language}) + fragment;
const checks = [];
const failures = [];
let browser;

async function settled(page, expected) {
  await page.waitForFunction(states => {
    const status = document.querySelector('[data-site-search-status]');
    return status && states.includes(status.dataset.state);
  }, expected, {timeout: 180000});
  return page.locator('[data-site-search-status]').getAttribute('data-state');
}

try {
  const launch = engine === 'chromium'
    ? {headless: true, args: ['--no-sandbox']}
    : {headless: true};
  const executable = engine === 'chromium' ? process.env.CHROMIUM_EXECUTABLE : process.env.FIREFOX_EXECUTABLE;
  if (executable) launch.executablePath = executable;
  browser = await playwright[engine].launch(launch);
  const context = await browser.newContext({viewport: {width: 1280, height: 1000}});
  const page = await context.newPage();
  page.setDefaultTimeout(60000);
  page.on('pageerror', error => failures.push(error.message));

  await page.goto(reader('grammar'));
  await page.locator('.doc-page[aria-busy="false"]').waitFor();
  assert.equal(requests.some(path => path.includes('search-index/')), false,
    'Ordinary reading must not download the full-text index');
  const order = await page.locator('[data-search-all]').evaluate(button => button.nextElementSibling?.matches('[data-find-input]'));
  assert.equal(order, true);
  checks.push('all is immediately before the input; ordinary documents do not fetch the search index');

  const query = 'lmx_stroud_cn_geg_01_1';
  await page.locator('[data-find-input]').fill(query);
  await page.locator('[data-search-all]').click();
  await page.waitForURL(url => url.searchParams.get('doc') === 'search' && url.searchParams.get('q') === query);
  assert.equal(await settled(page, ['complete', 'none', 'error']), 'complete');
  const items = page.locator('[data-site-search-results] > li');
  const firstPageCount = await items.count();
  assert.ok(firstPageCount > 0);
  assert.match(await items.first().textContent(), /lmx_stroud_cn_geg_01_1/i);
  const helpItem = page.locator('.site-search-result').filter({has: page.locator('.site-search-meta',
    {hasText: 'docs/core_catalog/bindings/help/base_stroud_rule.md'})}).first();
  await helpItem.waitFor();
  const resultHref = await helpItem.locator('a').getAttribute('href');
  assert.equal(new URL(resultHref).searchParams.get('lang'), 'en');
  assert.equal(new URL(resultHref).searchParams.get('find'), query);
  await helpItem.locator('a').click();
  await page.locator('.doc-page[aria-busy="false"]').waitFor();
  await page.waitForFunction(text => getSelection()?.toString().toLowerCase() === text, query);
  assert.equal(new URL(page.url()).searchParams.get('doc'), 'docs/core_catalog/bindings/help/base_stroud_rule.md');
  checks.push('all searches actual full help and opens the English result with its query selected in the viewer');

  await page.goto(reader('search', 'Массив PCM-отсчётов'));
  assert.equal(await settled(page, ['complete', 'none', 'error']), 'complete');
  assert.ok(await page.locator('.site-search-result').filter({hasText: 'media_miniaudio.ru.md'}).count() > 0);
  assert.ok(await page.locator('.site-search-snippet mark').filter({hasText: /Массив PCM-отсчётов/i}).count() > 0);
  checks.push('Russian Unicode queries match real argument meanings and highlight the source spelling');

  const emptyStart = requests.filter(path => path.includes('search-index/')).length;
  await page.goto(reader('search', '   '));
  assert.equal(await settled(page, ['empty', 'error']), 'empty');
  assert.equal(await page.locator('[data-site-search-results] > li').count(), 0);
  assert.equal(requests.filter(path => path.includes('search-index/')).length, emptyStart);
  checks.push('An empty query gives an explanation and performs no index download');

  const malicious = 'zzNoMatch_<img src=x onerror="window.searchInjected=1">_' + randomUUID();
  await page.goto(reader('search', malicious));
  assert.equal(await settled(page, ['complete', 'none', 'error']), 'none');
  assert.equal(await page.locator('.site-search img,.site-search script').count(), 0);
  assert.equal(await page.evaluate(() => window.searchInjected), undefined);
  checks.push('No-match and markup-like queries are safe literal text, with a clear completed result');

  await page.goto(reader('search', 'a'));
  await page.locator('[data-site-search-more]').waitFor({state: 'visible'});
  assert.equal(await page.locator('[data-site-search-results] > li').count(), 50);
  await page.locator('[data-site-search-more]').click();
  await page.waitForFunction(() => document.querySelectorAll('[data-site-search-results] > li').length > 50);
  await page.locator('[data-site-search-cancel]').click();
  assert.equal(await settled(page, ['cancelled', 'complete', 'error']), 'cancelled');
  const cancelledText = await page.locator('[data-site-search-status]').textContent();
  const retained = await page.locator('[data-site-search-results] > li').count();
  await page.waitForTimeout(250);
  assert.equal(await page.locator('[data-site-search-status]').textContent(), cancelledText);
  assert.equal(await page.locator('[data-site-search-results] > li').count(), retained);
  checks.push('Short queries perform full search, results paginate, and cancellation retains results without late updates');

  for (const path of [
    'lmx-dev/redesign/haiku/nesting/calls-gap.tsv',
    'third_party/lmx_c99_compact/vendor/h264bsd/LICENSE-APACHE-2.0',
    'third_party/lmx_c99_compact/vendor/apr/build/config.guess',
    'html/read.html',
  ]) {
    const expected = await readFile(join(project, path), 'utf8');
    const href = resultUrl({path, kind: 'source', line: 1}, '',
      {htmlDir: origin + '/LMX/html/', language: 'ru'});
    await page.goto(href.href);
    await page.locator('.doc-page[aria-busy="false"] pre').waitFor();
    assert.equal(await page.locator('.doc-page pre').textContent(), expected, path);
    assert.equal(await page.locator('.doc-page pre script,.doc-page pre iframe').count(), 0, path);
  }
  checks.push('Result URLs open TSV, versioned licence, extensionless build script and HTML as exact inert source text');

  const failed = await context.newPage();
  await failed.route('**/search-index/manifest.json', route => route.fulfill({status: 404, body: 'missing'}));
  await failed.goto(reader('search', query));
  assert.equal(await settled(failed, ['error', 'complete']), 'error');
  assert.match(await failed.locator('[data-site-search-status]').textContent(), /404/);
  assert.equal(await failed.locator('[data-site-search-cancel]').isVisible(), false);
  await failed.close();
  checks.push('An unavailable index reports failure, rather than claiming there are no matches');

  await page.goto(reader('search', query));
  assert.equal(await settled(page, ['complete', 'error']), 'complete');
  const screenshot = join(output, 'search-results.png');
  await page.screenshot({path: screenshot});
  assert.deepEqual(failures, []);
  const report = {result: 'PASS', engine, browser: await browser.version(), checks, firstPageCount,
    indexRequests: requests.filter(path => path.includes('search-index/')).length,
    screenshot, pageErrors: failures, network: 'Local HTTP; actual generated index; no external search service'};
  await writeFile(join(output, 'verification.json'), JSON.stringify(report, null, 2) + '\n');
  console.log(JSON.stringify(report, null, 2));
} finally {
  if (browser) await browser.close();
  await new Promise(resolve => server.close(resolve));
}
