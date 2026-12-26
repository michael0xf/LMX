// node time.mjs <the page> [<times>] : from the opening of the page to the first answer of a program, the loading with it: Chromium, a server here that packs by gzip, each time a browser with an
// empty cache. Without a limit of the network, then at 20 Mbit/s with 40 ms, as a home line has.
import http from 'node:http'; import fs from 'node:fs'; import zlib from 'node:zlib'; import { createRequire } from 'node:module';
const { chromium } = createRequire('/opt/')('playwright');
const [page, times = 5] = process.argv.slice(2), packed = zlib.gzipSync(fs.readFileSync(page), { level: 9 });
const server = http.createServer((q, a) => { if (q.url.startsWith('/lmx.html')) { a.writeHead(200, { 'content-type': 'text/html; charset=utf-8', 'content-encoding': 'gzip', 'content-length': packed.length }); a.end(packed); } else { a.writeHead(404); a.end(); } }).listen(0);
await new Promise(f => server.once('listening', f));
const middle = a => a.sort((x, y) => x - y)[a.length >> 1];
for (const [name, rate, delay] of [['no limit', 0, 0], ['20 Mbit/s, 40 ms', 2.5e6, 40]]) {
    const ready = [], first = [], next = [];
    for (let i = 0; i < Number(times); i++) {
        const browser = await chromium.launch(), tab = await browser.newPage();
        if (rate) { const s = await tab.context().newCDPSession(tab); await s.send('Network.enable'); await s.send('Network.emulateNetworkConditions', { offline: false, latency: delay, downloadThroughput: rate, uploadThroughput: rate }); }
        const t = performance.now(); await tab.goto(`http://localhost:${server.address().port}/lmx.html?lang=en`, { waitUntil: 'commit' });
        await tab.waitForFunction(() => { const b = document.getElementById('run'); return b && document.documentElement.dataset.ready && !b.disabled; }, null, { timeout: 60000, polling: 20 }); ready.push(performance.now() - t);
        const answer = async () => { await tab.click('#run'); await tab.waitForFunction(() => document.getElementById('output').textContent.startsWith('1: 4 0, 90\n') && document.getElementById('stop').disabled, null, { timeout: 60000, polling: 20 }); };
        await answer(); first.push(performance.now() - t); const n = performance.now(); await answer(); next.push(performance.now() - n);
        await browser.close();
    }
    console.log(`${name}: ready ${middle(ready).toFixed(0)} ms, the first answer ${middle(first).toFixed(0)} ms after the opening; the next run ${middle(next).toFixed(0)} ms (the middle of ${times}); ${packed.length} bytes over the network`);
}
server.close();
