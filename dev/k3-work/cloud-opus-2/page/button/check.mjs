// node check.mjs <the folder of build.mjs> <repository> [<folder for pictures>] : the button on the site's own documents, in Chromium, with no change of the site: the reader's page is served as it
// is, and the one call that the reader would make is made from here. What is loaded before a press, the time from a press to the answer, the stop, the close.
import fs from 'node:fs'; import http from 'node:http'; import path from 'node:path'; import { createRequire } from 'node:module';
const { chromium } = createRequire('/opt/')('playwright'), [folder, repo, pictures] = process.argv.slice(2), types = { html: 'text/html', js: 'text/javascript', mjs: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml' };
let sent = [];
const server = http.createServer((q, a) => { const name = decodeURIComponent(new URL(q.url, 'http://x').pathname), file = name.startsWith('/html/run/') ? path.join(folder, name.slice(10)) : path.join(repo, name); if (!fs.existsSync(file) || fs.statSync(file).isDirectory()) { a.writeHead(404); return a.end(); } const b = fs.readFileSync(file); if (name.startsWith('/html/run/')) sent.push([name.slice(10), b.length]); a.writeHead(200, { 'content-type': types[file.split('.').pop()] || 'application/octet-stream' }); a.end(b); });
await new Promise(r => server.listen(0, '127.0.0.1', r));
const browser = await chromium.launch(), site = `http://127.0.0.1:${server.address().port}/html/`, faults = []; let wrong = 0;
const told = (name, right, ...what) => { if (!right) wrong++; console.log(right ? 'ok ' : 'NOT', name, '|', ...what); };
const opened = async (doc, lang, slow) => {
    const tab = await (await browser.newContext({ viewport: { width: 1200, height: 900 }, deviceScaleFactor: 2 })).newPage(); tab.on('pageerror', e => faults.push(e.message));
    await tab.goto(`${site}read.html?doc=${doc}&lang=${lang}`); await tab.waitForFunction(() => document.querySelector('[aria-busy="false"] pre.lmx-highlight'), null, { timeout: 20000 });
    sent = []; if (slow) { const c = await tab.context().newCDPSession(tab); await c.send('Network.emulateNetworkConditions', { offline: false, latency: 40, downloadThroughput: 2.5e6, uploadThroughput: 1e6 }); }
    const count = await tab.evaluate(async lang => (await import(new URL('run/button.mjs', location.href).href)).buttons(document.querySelector('[aria-busy="false"]'), lang), lang);
    return { tab, count };
};
const press = async (tab, i) => { const t = Date.now(); await tab.locator('.lmx-run-open').nth(i).click(); await tab.waitForFunction(() => /^(Done in|Выполнено за|The kernel|Ядро|Stopped|Остановлено)/.test(document.querySelector('.lmx-run:last-of-type [role=status], .lmx-run [role=status]').textContent), null, { timeout: 60000 }); return Date.now() - t; };
const all = process.argv[5] ? [[process.argv[5], 'ru']] : [['html/textbook/textbook.ru.md', 'ru'], ['semantics', 'en'], ['guide', 'en']];
for (const [doc, lang] of all) for (const slow of [false, true]) {
    const { tab, count } = await opened(doc, lang, slow), before = sent.reduce((n, s) => n + s[1], 0);
    told(`${doc}: buttons`, count > 0 && before < 20000, count, 'of', await tab.locator('pre.lmx-highlight').count(), 'blocks; loaded before a press', before, 'bytes');
    if (!count) continue;
    const ms = await press(tab, 0), text = () => tab.textContent('.lmx-run pre');
    told(`the first press${slow ? ', 20 Mbit/s and 40 ms' : ''}`, (await text()).length > 1, ms, 'ms,', sent.reduce((n, s) => n + s[1], 0) - before, 'bytes,', JSON.stringify(await text()));
    if (pictures && !slow) { await tab.locator('.lmx-run').scrollIntoViewIfNeeded(); await tab.screenshot({ path: `${pictures}/button-${lang}.png` }); }
    if (slow) continue;
    await tab.fill('.lmx-run textarea', 'while: 1\n    1'); await tab.click('.lmx-run button >> nth=0'); await tab.waitForFunction(() => /^(Running|Работает)/.test(document.querySelector('.lmx-run [role=status]').textContent)); await tab.click('.lmx-run button >> nth=1');
    told('stopped by hand', /^(Stopped by you|Остановлено вами)$/.test(await tab.textContent('.lmx-run [role=status]')), '');
    await tab.fill('.lmx-run textarea', 'c.printf("%d\\n" 6 * 7)'); await tab.click('.lmx-run button >> nth=0'); await tab.waitForFunction(() => document.querySelector('.lmx-run pre').textContent === '42\n', null, { timeout: 30000 }); told('a run after it', true, '');
    await tab.click('.lmx-run button >> nth=2'); told('closed', await tab.locator('.lmx-run').count() === 0 && await tab.locator('.lmx-run-open:visible').count() === count, '');
}
if (faults.length) { wrong++; console.log('faults:', faults.slice(0, 5)); }
await browser.close(); server.close(); console.log(wrong ? wrong + ' wrong' : 'all right'); process.exit(wrong ? 1 : 0);
