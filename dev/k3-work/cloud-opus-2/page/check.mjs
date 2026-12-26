// node check.mjs <the page> [<folder for pictures>] : the page in Chromium, opened from the disk: every example in both languages, the programs of more/, a loop with no end stopped by the limit and by hand, a run after each,
// a recursion with no end, a text the reader refuses, the standard input, output without end. Exit 0 where all is as said.
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module'; import { fileURLToPath, pathToFileURL } from 'node:url';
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
// the examples of the page, in both languages
const lap = n => ['4 0, 90', '4 4, 180', '0 4, 270', '0 0, 0'].map((w, i) => `${n * 4 + i + 1}: ${w}\n`).join('');
const answers = ['1: 4 0, 90\n', lap(0), '1: 8 0, 90\n2: 8 8, 180\n3: 0 8, 270\n4: 0 0, 0\n', lap(0) + lap(1), '1: 4 0, 120\n2: 2 3.46, 240\n3: 0 0, 0\n', lap(0), '1\n0\n'];
const one = {};
for (const lang of ['en', 'ru']) {
    if (lang === 'ru') await tab.click('#other');
    for (let i = 0; i < answers.length; i++) { await tab.selectOption('#pick', String(i)); const text = await tab.inputValue('#program'), r = await run(); told(lang + ' example ' + (i + 1), r[0] === answers[i] && /^(Done in|Выполнено за) \d+ (ms|мс)$/.test(r[1]) && !/ \| /.test(text) && /[а-я]/i.test(text) === (lang === 'ru' && i < 7), r); if (i === 1 && pictures) await tab.screenshot({ path: `${pictures}/page-${lang}.png` }); }
}
await tab.selectOption('#pick', '1'); await tab.click('#other'); told('an example follows the language', (await tab.inputValue('#program')).includes('# The step'), ['', '', 0]);
await tab.fill('#program', '# mine'); await tab.click('#other'); await tab.click('#other'); told('a changed text stays', (await tab.inputValue('#program')) === '# mine', ['', '', 0]);
const program = async (name, text, right, input = '') => { await tab.fill('#program', text); await tab.fill('#input', input); const r = await run(); told(name, right(r), r); };
// more/: other forms of the language, each a program of its own
const more = path.join(path.dirname(fileURLToPath(import.meta.url)), 'more'), said = ['fib(0) = 0\nfib(5) = 5\nfib(10) = 55\nfib(15) = 610\n', '85\n', '15\n', '1021\n', '7\n', '4\n', 'turn 1\nturn 2\nturn 3\n'];
for (const [i, f] of fs.readdirSync(more).sort().entries()) await program(f, fs.readFileSync(path.join(more, f), 'utf8'), r => r[0] === said[i]);
await tab.selectOption('#pick', '7'); await tab.fill('#limit', '3');
let r = await run(); told('no end, the limit', r[0].includes('50000') && r[1].startsWith('Stopped: no end'), r);
if (pictures) await tab.screenshot({ path: pictures + '/page-stopped.png' });
await tab.selectOption('#pick', '1'); r = await run(); told('a run after it', r[0] === lap(0), r);
await tab.selectOption('#pick', '7'); await tab.fill('#limit', '60'); await tab.click('#run'); await tab.waitForFunction(() => document.getElementById('output').textContent.includes('50000')); await tab.click('#stop'); await ended();
told('no end, by hand', (await tab.textContent('#status')) === 'Stopped by you', [await tab.textContent('#output'), await tab.textContent('#status'), 0]);
await program('a recursion with no end', 'Down:\n    n :int\n    return: int\n    of:\n        return: 1 + Down\\of(n + 1)\nc.printf("%d\\n" Down\\of(1))', r => /stack|deeper/.test(r[0] + r[1]));
await program('a recursion of 200', 'Down:\n    n :int\n    return: int\n    of:\n        if: n = 0\n            return: 0\n        return: 1 + Down\\of(n - 1)\nc.printf("%d\\n" Down\\of(200))', r => r[0] === '200\n');
await program('a text the reader refuses', 'c.printf("a\n', r => r[0].includes('program.lm2:'));
await program('a refusal shows its exit', 'c.nothing(1)', r => r[0].includes('the program stops:') && /^The kernel refused: exit 65, /.test(r[1]));
await program('a program that leaves with 65 is no refusal', 'c.exit(65)', r => r[0] === '' && r[1].startsWith('Done in '));
await program('output with no end', 'while: 1\n    c.printf("line\\n")', r => r[1] === 'Stopped: too much output' && r[0].length === 200000);
await program('after all of them', 'c.printf("%s %d\\n" "still" 1)', r => r[0] === 'still 1\n');
if (pictures) { await tab.click('#other'); await tab.selectOption('#pick', '1'); await run(); await tab.setViewportSize({ width: 390, height: 844 }); await tab.screenshot({ path: pictures + '/page-phone.png', fullPage: true }); }
if (faults.length) { wrong++; console.log('faults of the page:', faults.slice(0, 5)); }
await browser.close(); console.log(wrong ? wrong + ' wrong' : 'all right'); process.exit(wrong ? 1 : 0);
