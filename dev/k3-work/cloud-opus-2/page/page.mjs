// The page: a text on the left, what the program writes on the right. The module and the text of the kernel stand in the page itself, packed.
const say = {
    en: { title: 'LMX in the browser', about: 'The LMX kernel, compiled to WebAssembly, reads this program and its interpreter runs it here, on your computer.', run: 'Run', stop: 'Stop', program: 'Program', output: 'Output',
        input: 'Standard input', loading: 'Preparing the kernel…', ready: ms => `Ready in ${ms} ms`, running: 'Running…', done: ms => `Done in ${ms} ms`, refused: (exit, ms) => `The kernel refused: exit ${exit}, ${ms} ms`, user: 'Stopped by you', time: s => `Stopped: no end in ${s} seconds`,
        much: 'Stopped: too much output', stack: 'Stopped: the calls went deeper than this browser allows', trap: 'Stopped: ', failed: 'The kernel did not start: ', examples: 'Examples', limit: 'Time limit, s', other: 'Русский' },
    ru: { title: 'LMX в браузере', about: 'Ядро LMX, собранное в WebAssembly, читает эту программу, и его интерпретатор исполняет её здесь, на вашем компьютере.', run: 'Запустить', stop: 'Остановить', program: 'Программа', output: 'Вывод',
        input: 'Стандартный ввод', loading: 'Готовлю ядро…', ready: ms => `Готово за ${ms} мс`, running: 'Работает…', done: ms => `Выполнено за ${ms} мс`, refused: (exit, ms) => `Ядро отказало: выход ${exit}, ${ms} мс`, user: 'Остановлено вами', time: s => `Остановлено: программа не закончилась за ${s} с`,
        much: 'Остановлено: слишком длинный вывод', stack: 'Остановлено: вызовы ушли глубже, чем позволяет этот браузер', trap: 'Остановлено: ', failed: 'Ядро не запустилось: ', examples: 'Примеры', limit: 'Предел, с', other: 'English' } };
const $ = id => document.getElementById(id), asked = new URLSearchParams(location.search);
// the language of the site: of the address, then the one that its reader keeps, then the browser's
let kept; try { kept = localStorage.getItem('lmx-language'); } catch {}
let lang = asked.get('lang') || kept || (navigator.language.startsWith('ru') ? 'ru' : 'en'), words = say[lang] || say.en;
const began = performance.now(), examples = JSON.parse($('examples').textContent), make = URL.createObjectURL(new Blob([$('worker').textContent], { type: 'text/javascript' }));
let worker, able = false, busy = false, clock, module, text, status = () => words.loading;

const show = () => { $('status').textContent = status(); $('run').disabled = !able || busy; $('stop').disabled = !busy; };
// what has come is written once a frame of the screen: a program may write thousands of lines in one
let come = [];
const written = () => {
    const box = $('output');
    for (const [what, to] of come) { let last = box.lastChild; if (!last || last.className !== 'o' + to) { last = document.createElement('span'); last.className = 'o' + to; box.append(last); } last.append(what); }
    if (come.length) box.scrollTop = box.scrollHeight;
    come = [];
};
const put = (what, to) => { const last = come[come.length - 1]; if (last && last[1] === to) last[0] += what; else { if (!come.length) requestAnimationFrame(written); come.push([what, to]); } };
const ended = said => { written(); busy = false; clearTimeout(clock); status = said; show(); };
function start(first) {
    worker = new Worker(make);
    worker.onmessage = ({ data }) => {
        if (data.ready) { able = true; const ms = Math.round(performance.now() - began); if (first) { status = () => words.ready(ms); document.documentElement.dataset.ready = ms; } show(); }
        else if (data.failed) { status = () => words.failed + data.failed; show(); }
        else if (data.out !== undefined) put(data.out, data.to);
        else if (data.done) ended(() => data.much ? words.much : data.stopped === 'stack' ? words.stack : data.stopped ? words.trap + data.stopped : (data.refused ? words.refused : (exit, ms) => words.done(ms))(data.exit, Math.round(data.ms)));
    };
    // the engine gives a worker about a megabyte of stack or less: an eighth of half of it goes to the program (wasm/system.c)
    worker.postMessage({ module, text, stack: 65536 });
}
// a program that does not end holds its thread: the thread goes, and another is made ready
function stop(said) { worker.terminate(); able = false; ended(said); start(false); }
function run() {
    if (!able || busy) return;
    const seconds = Math.max(1, Number($('limit').value) || 10);
    come = []; $('output').replaceChildren(); busy = true; status = () => words.running; show();
    clock = setTimeout(() => stop(() => words.time(seconds)), seconds * 1000);
    worker.postMessage({ program: $('program').value + '\n', input: $('input').value });
}
function speak() {
    words = say[lang] || say.en; document.documentElement.lang = lang; document.title = words.title;
    for (const e of document.querySelectorAll('[data-say]')) e.textContent = words[e.dataset.say];
    $('pick').replaceChildren(...examples.map((e, i) => { const o = document.createElement('option'); o.value = i; o.textContent = (e[lang] || e.en).name; o.selected = i === Number($('pick').dataset.at || 0); return o; }));
    show();
}
const pick = i => { $('pick').dataset.at = i; $('program').value = (examples[i][lang] || examples[i].en).program; };
$('pick').onchange = () => pick(Number($('pick').value));
$('run').onclick = run; $('stop').onclick = () => stop(() => words.user);
// an example that was not changed goes to the other language with the page
$('other').onclick = () => { const at = Number($('pick').dataset.at), same = $('program').value === (examples[at][lang] || examples[at].en).program; lang = lang === 'ru' ? 'en' : 'ru'; try { localStorage.setItem('lmx-language', lang); } catch {} speak(); if (same) pick(at); };
$('program').onkeydown = e => {
    if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); run(); }
    if (e.key === 'Tab' && !e.shiftKey && !e.ctrlKey && !e.altKey) { e.preventDefault(); document.execCommand('insertText', false, '    '); }
};
speak(); pick(0);
const unpacked = async id => { const packed = Uint8Array.from(atob($(id).textContent.trim()), c => c.charCodeAt(0)); $(id).remove(); return new Uint8Array(await new Response(new Blob([packed]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()); };
try { [module, text] = await Promise.all([unpacked('module').then(b => WebAssembly.compile(b)), unpacked('text')]); start(true); } catch (e) { status = () => words.failed + (e.message || e); show(); }
