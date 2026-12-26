// node check.mjs <the page> [<folder for pictures>] : the page in Chromium, opened from the disk: every example, a loop with no end stopped by the limit and by hand, a run after each,
// a recursion with no end, a text the reader refuses, the standard input, output without end. Exit 0 where all is as said.
import { createRequire } from 'node:module'; import { pathToFileURL } from 'node:url';
const { chromium } = createRequire('/opt/')('playwright');
const [page, pictures] = process.argv.slice(2), browser = await chromium.launch(), tab = await browser.newPage({ viewport: { width: 1280, height: 800 }, deviceScaleFactor: 2 });
const faults = []; let wrong = 0;
tab.on('pageerror', e => faults.push(e.message)); tab.on('console', m => { if (m.type() === 'error') faults.push(m.text()); });
const began = Date.now();
await tab.goto(pathToFileURL(page).href + '?lang=en');
await tab.waitForFunction(() => document.documentElement.dataset.ready, null, { timeout: 60000 });
console.log('ready, ms since the page began:', await tab.evaluate(() => document.documentElement.dataset.ready), '; from the opening:', Date.now() - began);
const ended = () => tab.waitForFunction(() => document.getElementById('stop').disabled, null, { timeout: 60000 });
const run = async () => { await tab.waitForFunction(() => !document.getElementById('run').disabled, null, { timeout: 60000 }); const t = Date.now(); await tab.click('#run'); await ended(); return [await tab.textContent('#output'), await tab.textContent('#status'), Date.now() - t]; };
const told = (name, right, [out, status, ms]) => { if (!right) wrong++; console.log(right ? 'ok ' : 'NOT', name, '|', JSON.stringify(out.length > 90 ? out.slice(0, 40) + ' … ' + out.slice(-40) : out), '|', status, '|', ms, 'ms'); };
const answers = ['fib(0) = 0\nfib(5) = 5\nfib(10) = 55\nfib(15) = 610\n', '85\n', '15\n', '1021\n', '7\n', '4\n', 'turn 1\nturn 2\nturn 3\n'];
for (let i = 0; i < answers.length; i++) { await tab.selectOption('#pick', String(i)); const r = await run(); told('example ' + (i + 1), r[0] === answers[i], r); if (i === 0 && pictures) await tab.screenshot({ path: pictures + '/page-en.png' }); }
await tab.selectOption('#pick', '7'); await tab.fill('#limit', '3');
let r = await run(); told('no end, the limit', r[0].includes('50000') && r[1].startsWith('Stopped: no end'), r);
if (pictures) await tab.screenshot({ path: pictures + '/page-stopped.png' });
await tab.selectOption('#pick', '1'); r = await run(); told('a run after it', r[0] === '85\n', r);
await tab.selectOption('#pick', '7'); await tab.fill('#limit', '60'); await tab.click('#run'); await tab.waitForFunction(() => document.getElementById('output').textContent.includes('50000')); await tab.click('#stop'); await ended();
told('no end, by hand', (await tab.textContent('#status')) === 'Stopped by you', [await tab.textContent('#output'), await tab.textContent('#status'), 0]);
const program = async (name, text, right, input = '') => { await tab.fill('#program', text); await tab.fill('#input', input); const r = await run(); told(name, right(r), r); };
await program('a recursion with no end', 'Down:\n    n :int\n    return: int\n    of:\n        return: 1 + Down\\of(n + 1)\nc.printf("%d\\n" Down\\of(1))', r => /stack|deeper/.test(r[0] + r[1]));
await program('a recursion of 200', 'Down:\n    n :int\n    return: int\n    of:\n        if: n = 0\n            return: 0\n        return: 1 + Down\\of(n - 1)\nc.printf("%d\\n" Down\\of(200))', r => r[0] === '200\n');
await program('a text the reader refuses', 'c.printf("a\n', r => r[0].includes('program.lm2:'));
await program('output with no end', 'while: 1\n    c.printf("line\\n")', r => r[1] === 'Stopped: too much output' && r[0].length === 200000);
await program('after all of them', 'c.printf("%s %d\\n" "still" 1)', r => r[0] === 'still 1\n');
if (pictures) { await tab.click('#other'); await tab.selectOption('#pick', '4'); await run(); await tab.setViewportSize({ width: 390, height: 844 }); await tab.screenshot({ path: pictures + '/page-phone.png', fullPage: true }); }
if (faults.length) { wrong++; console.log('faults of the page:', faults.slice(0, 5)); }
await browser.close(); console.log(wrong ? wrong + ' wrong' : 'all right'); process.exit(wrong ? 1 : 0);
