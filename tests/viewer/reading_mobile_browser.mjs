#!/usr/bin/env node
/** Reading illustrations, introduction paragraph 41 and copied navigation URLs. */
import assert from 'node:assert/strict';
import {readFile, writeFile, mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {createRequire} from 'node:module';
import {resolve, join, extname, sep} from 'node:path';
import {fileURLToPath} from 'node:url';

const root = fileURLToPath(new URL('../../', import.meta.url));
const option = (name, fallback) => {
  const index = process.argv.indexOf(name);
  return index < 0 ? fallback : process.argv[index + 1];
};
const engine = option('--browser', 'chromium');
const output = option('--output-dir', null);
if (output) await mkdir(resolve(output), {recursive:true});
assert(['chromium', 'firefox'].includes(engine));
const require = createRequire(import.meta.url);
let playwright;
try { playwright = require('playwright'); }
catch { playwright = require(join(process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES, 'playwright')); }
const mime = {'.html':'text/html', '.js':'text/javascript', '.mjs':'text/javascript',
  '.css':'text/css', '.json':'application/json', '.svg':'image/svg+xml', '.png':'image/png'};
const server = createServer(async (request, response) => {
  try {
    const pathname = decodeURIComponent(new URL(request.url, 'http://localhost').pathname);
    if (!pathname.startsWith('/LMX/')) { response.writeHead(404).end(); return; }
    if (pathname === '/LMX/docs/viewer-image-fixture.md') {
      response.writeHead(200, {'Content-Type':'text/plain; charset=utf-8'}).end(
        '# Ordinary document images\n\n![Raster illustration](spec/patterns/validation/previews/final_xlsx_contact_01.png)'
        + '\n\n![Ordinary SVG](viewer-image-fixture.svg)\n');
      return;
    }
    if (pathname === '/LMX/docs/viewer-image-fixture.svg') {
      response.writeHead(200, {'Content-Type':'image/svg+xml'}).end(
        '<svg xmlns="http://www.w3.org/2000/svg" width="800" height="400" viewBox="0 0 800 400">'
        + '<rect width="800" height="400" fill="#123456"/><circle cx="400" cy="200" r="100" fill="#abcdef"/></svg>');
      return;
    }
    const path = resolve(root, pathname.slice('/LMX/'.length));
    if (!path.startsWith(root.endsWith(sep) ? root : root + sep)) { response.writeHead(403).end(); return; }
    const bytes = await readFile(path);
    response.writeHead(200, {'Content-Type':(mime[extname(path)] || 'text/plain') + '; charset=utf-8',
      'Cache-Control':'no-store'}).end(bytes);
  } catch { response.writeHead(404).end(); }
});
await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
const base = 'http://127.0.0.1:' + server.address().port + '/LMX/';
const reader = (name, language = 'ru') => base + 'html/read.html?'
  + new URLSearchParams({doc:'html/reading/' + name + '.' + language + '.md', lang:language});
const checks = [], images = [], introductions = [], errors = [], screenshots = [];
let browser;
async function frames(page) {
  await page.evaluate(async () => {
    await document.fonts.ready;
    for (let count = 0; count < 3; count++) await new Promise(resolve => requestAnimationFrame(resolve));
  });
}
async function ready(page) {
  await page.locator('.doc-page[aria-busy="false"]').waitFor();
  assert.equal(await page.locator('.file-load').count(), 0, 'The requested document must load');
  await frames(page);
}
async function illustrationSizes(page, label, selector = 'img.reading-illustration', reserved = true) {
  await page.waitForFunction(selector => {
    const images = [...document.querySelectorAll(selector)];
    return images.length > 0 && images.every(image => image.complete && image.naturalWidth > 0);
  }, selector);
  await frames(page);
  const result = await page.evaluate(selector => ({
    viewport:document.documentElement.clientWidth,
    scrollWidth:document.documentElement.scrollWidth,
    images:[...document.querySelectorAll(selector)].map(image => {
      const box = image.getBoundingClientRect(), column = image.closest('.line-content');
      return {file:image.src.split('/').at(-1), left:box.left, right:box.right,
        width:box.width, height:box.height, naturalWidth:image.naturalWidth, naturalHeight:image.naturalHeight,
        reservedWidth:Number(image.getAttribute('width')), reservedHeight:Number(image.getAttribute('height')),
        available:column.clientWidth, columnScrollWidth:column.scrollWidth};
    }),
  }), selector);
  assert(result.scrollWidth <= result.viewport + 1, label + ': page has no horizontal overflow');
  for (const image of result.images) {
    // SVG dimensions may contain half pixels; naturalWidth/naturalHeight are
    // integer DOM properties, while the reserved attributes retain the ratio.
    const naturalWidth = reserved ? image.reservedWidth : image.naturalWidth;
    const naturalHeight = reserved ? image.reservedHeight : image.naturalHeight;
    assert(Math.abs(image.width - Math.min(naturalWidth, image.available)) <= 1,
      label + ': ' + image.file + ' retains natural size or fits the available column');
    assert(Math.abs(image.height - image.width * naturalHeight / naturalWidth) <= 1,
      label + ': ' + image.file + ' preserves its aspect ratio');
    assert(image.left >= -1 && image.right <= result.viewport + 1, label + ': image stays on screen');
    assert(image.columnScrollWidth <= image.available + 1, label + ': image needs no horizontal scroll');
    if (reserved) {
      assert(Math.abs(image.reservedWidth - image.naturalWidth) <= 1, label + ': natural width is reserved');
      assert(Math.abs(image.reservedHeight - image.naturalHeight) <= 1, label + ': natural height is reserved');
    }
  }
  images.push({label, ...result});
  return result;
}
try {
  const launch = {headless:true, ...(engine === 'chromium' ? {args:['--no-sandbox']} : {})};
  const executable = engine === 'chromium' ? process.env.CHROMIUM_EXECUTABLE : process.env.FIREFOX_EXECUTABLE;
  if (executable) launch.executablePath = executable;
  browser = await playwright[engine].launch(launch);
  const context = await browser.newContext({viewport:{width:375, height:812}});
  const page = await context.newPage();
  page.setDefaultTimeout(30000);
  page.on('pageerror', error => errors.push(error.message));
  for (const name of ['index', 'encryption']) {
    await page.goto(reader(name)); await ready(page);
    for (const width of [375, 320, 1280]) {
      await page.setViewportSize({width, height:812});
      const sizes = await illustrationSizes(page, name + ' ' + width + 'px');
      if (width === 320 || name === 'encryption' && width === 375)
        assert(sizes.images.some(image => image.width < image.reservedWidth), 'Wide mobile images shrink');
      if (name === 'index' && width === 1280)
        assert(sizes.images.every(image => Math.abs(image.width - image.reservedWidth) <= 1),
          'Roomy index teasers keep their natural width');
      if (output && name === 'encryption' && width === 375) {
        await page.locator('img.reading-illustration').first().evaluate(image => image.scrollIntoView({block:'start'}));
        await frames(page);
        const file = join(resolve(output), 'encryption-ru-375.png');
        await page.screenshot({path:file}); screenshots.push(file);
      }
    }
  }
  checks.push('Reading index teasers and topic diagrams shrink proportionally at 320/375px, retain natural size where it fits, and reflow on resize');

  await page.setViewportSize({width:375, height:812});
  await page.goto(reader('memory')); await ready(page);
  await illustrationSizes(page, 'memory 375px');
  if (output) {
    await page.locator('img.reading-illustration').first().evaluate(image => image.scrollIntoView({block:'start'}));
    await frames(page);
    const file = join(resolve(output), 'memory-ru-375.png');
    await page.screenshot({path:file}); screenshots.push(file);
  }
  await page.goto(base + 'html/read.html?doc=docs/viewer-image-fixture.md&lang=en'); await ready(page);
  assert.equal(await page.locator('img.reading-illustration').count(), 0, 'The fixture exercises ordinary Markdown images');
  for (const width of [320, 1280]) {
    await page.setViewportSize({width, height:812});
    await illustrationSizes(page, 'ordinary PNG/SVG ' + width + 'px', '.doc-page img', false);
  }
  checks.push('Ordinary Markdown PNG and SVG images also fit their columns on mobile and preserve natural dimensions where space permits');

  for (const viewport of [{width:375, height:812}, {width:1100, height:420}]) {
    await page.setViewportSize(viewport);
    for (const language of ['ru', 'en']) {
      await page.goto(base + 'html/introduction.html?lang=' + language); await ready(page);
      const arrival = new URL(page.url()).searchParams.get('arrival');
      assert.equal(await page.locator('#md-project-documents').evaluate(element => element.closest('.line-row').dataset.line), '41');
      for (let repeat = 0; repeat < 2; repeat++) {
        await page.evaluate(() => window.scrollTo(0, 0));
        const link = page.locator('.project-documents-link');
        assert.equal(new URL(await link.getAttribute('href')).hash, '#project-documents');
        await link.click(); await ready(page);
        const position = await page.locator('.line-row[data-line="41"]').evaluate(row => ({
          top:row.getBoundingClientRect().top,
          headerBottom:document.querySelector('.toolbar-row').getBoundingClientRect().bottom,
          text:row.querySelector('.line-content').textContent,
        }));
        assert(position.top >= position.headerBottom - 2 && position.top < position.headerBottom + 12,
          language + ': paragraph 41 begins immediately below the fixed toolbar');
        assert.match(await page.evaluate(() => window.captureReaderPosition()), /-line-41$/);
        assert.equal(new URL(page.url()).searchParams.get('arrival'), arrival, 'Repeated jumps preserve the original arrival');
        introductions.push({language, viewport, repeat:repeat + 1, ...position});
        if (output && viewport.width === 375 && language === 'ru' && repeat === 0) {
          const file = join(resolve(output), 'introduction-paragraph-41-ru-375.png');
          await page.screenshot({path:file}); screenshots.push(file);
        }
      }
    }
  }
  checks.push('The fixed introduction link reaches paragraph 41 below the toolbar in both languages, on desktop and mobile, including repeated clicks');

  await page.goto(reader('index')); await ready(page);
  const topic = page.locator('.doc-page a').filter({hasText:'Как encryption и authentication защищают сообщение'}).first();
  const expectedHash = new URL(await topic.getAttribute('href')).hash;
  await topic.click(); await ready(page);
  const copied = page.url(), parsed = new URL(copied);
  assert.match(parsed.searchParams.get('trail'), /^v2:reading\/index\.ru;/);
  assert.match(parsed.searchParams.get('arrival'), /^v2:@reading\/encryption\.ru;/);
  assert(!/%(?:D0|D1|25)/i.test(copied), 'Known document titles stay short after browser serialization');
  assert.equal(new URL(await page.locator('.navigation-current-link').getAttribute('href')).hash, expectedHash);
  const fresh = await browser.newContext({viewport:{width:375, height:812}});
  const copiedPage = await fresh.newPage();
  await copiedPage.goto(copied); await ready(copiedPage);
  assert.deepEqual(await copiedPage.locator('.navigation-ancestor-link').allTextContents(), ['Занимательное чтение']);
  assert.equal(await copiedPage.locator('.navigation-current-link').innerText(), 'Как encryption и authentication защищают сообщение');
  assert.equal(new URL(await copiedPage.locator('.navigation-current-link').getAttribute('href')).hash, expectedHash);
  await fresh.close();
  checks.push('An ordinary reading link survives copying into a fresh browser context with short aliases, the same arrival anchor, and readable breadcrumb titles');
  assert.deepEqual(errors, [], 'No reader JavaScript errors');
  const report = {status:'PASS', browser:engine, browserVersion:browser.version(), checks, images, introductions, screenshots};
  if (output) {
    await writeFile(join(resolve(output), 'reading-mobile.json'), JSON.stringify(report, null, 2) + '\n');
  }
  console.log(JSON.stringify(report, null, 2));
} finally {
  await browser?.close();
  await new Promise(resolve => server.close(resolve));
}
