// The button under a code block of a document. The reader calls `buttons(root, lang)` once the document stands: nothing but programs.json (a few KB) is loaded before a button is pressed.
// A block has a button where programs.json names a program that holds the block's text whole: made by build.mjs, so a block that was changed in the book loses its button and never runs an
// older text.
const say = { en: { run: 'Run', stop: 'Stop', close: 'Close', loading: 'Loading the kernel…', running: 'Running…', done: ms => `Done in ${ms} ms`, refused: (exit, ms) => `The kernel refused: exit ${exit}, ${ms} ms`, time: 'Stopped: no end in 10 seconds', user: 'Stopped by you', much: 'Stopped: too much output', stack: 'Stopped: the calls went deeper than this browser allows', trap: 'Stopped: ', failed: 'The kernel did not start: ', program: 'Program', output: 'Output' },
    ru: { run: 'Выполнить', stop: 'Остановить', close: 'Закрыть', loading: 'Загружаю ядро…', running: 'Работает…', done: ms => `Выполнено за ${ms} мс`, refused: (exit, ms) => `Ядро отказало: выход ${exit}, ${ms} мс`, time: 'Остановлено: программа не закончилась за 10 с', user: 'Остановлено вами', much: 'Остановлено: слишком длинный вывод', stack: 'Остановлено: вызовы ушли глубже, чем позволяет этот браузер', trap: 'Остановлено: ', failed: 'Ядро не запустилось: ', program: 'Программа', output: 'Вывод' } };
const at = name => new URL(name, import.meta.url), got = async name => { const r = await fetch(at(name)); if (!r.ok) throw new Error(`${name}: ${r.status}`); return r; };
const unpacked = async name => new Uint8Array(await new Response((await got(name)).body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
const made = (tag, more = {}, ...inner) => { const e = Object.assign(document.createElement(tag), more); e.append(...inner); return e; };
let kernel, worker, now; // the module and its text, once for the document; the one thread; the panel whose program runs

// a thread that is ready to run: the kernel is loaded at the first press
async function ready() {
    if (worker) return worker;
    kernel ||= Promise.all([unpacked('runner.wasm.gz').then(b => WebAssembly.compile(b)), unpacked('lmx.lmx.gz')]).catch(e => { kernel = 0; throw e; });
    const [module, text] = await kernel, one = new Worker(at('worker.mjs'), { type: 'module' });
    await new Promise((yes, no) => { one.onmessage = ({ data }) => data.ready ? yes() : no(new Error(data.failed)); one.onerror = e => no(new Error(e.message)); one.postMessage({ module, text, stack: 65536 }); });
    return worker = one;
}
function panel(pre, name, words) {
    const program = made('textarea', { spellcheck: false, ariaLabel: words.program }), output = made('pre', { tabIndex: 0, ariaLabel: words.output }), status = made('span'), run = made('button', { type: 'button' }, words.run), stop = made('button', { type: 'button', disabled: true }, words.stop), close = made('button', { type: 'button' }, words.close);
    status.setAttribute('role', 'status');
    const box = made('div', { className: 'lmx-run' }, program, made('div', { className: 'lmx-run-bar' }, run, stop, close, status), output);
    let clock;
    const ended = what => { clearTimeout(clock); status.textContent = what; run.disabled = false; stop.disabled = true; now = 0; };
    const halt = what => { worker?.terminate(); worker = 0; ended(what); };
    const start = async () => {
        if (now) now.halt(words.user);
        now = { halt }; const mine = now; run.disabled = true; stop.disabled = false; output.textContent = ''; status.textContent = words.loading;
        let one;
        try { one = await ready(); } catch (e) { if (now === mine) ended(words.failed + e.message); return; }
        if (now !== mine) return;
        status.textContent = words.running; clock = setTimeout(() => halt(words.time), 10000);
        one.onmessage = ({ data }) => { if (data.out !== undefined) output.append(data.out); else if (data.done) { const ms = Math.round(data.ms); ended(data.much ? words.much : data.stopped === 'stack' ? words.stack : data.stopped ? words.trap + data.stopped : data.refused ? words.refused(data.exit, ms) : words.done(ms)); } };
        one.postMessage({ program: program.value + '\n', input: '' });
    };
    run.onclick = start; stop.onclick = () => halt(words.user);
    // the closed panel gives back what the thread holds: about 300 MB while a program runs
    close.onclick = () => { if (worker && document.querySelectorAll('.lmx-run').length === 1) { worker.terminate(); worker = 0; } if (now?.halt === halt) ended(''); box.remove(); pre.nextElementSibling.hidden = false; };
    got('programs/' + name).then(r => r.text()).then(text => { program.value = text; program.rows = Math.min(16, text.split('\n').length); start(); }, e => { status.textContent = words.failed + e.message; });
    return box;
}
export async function buttons(root, lang) {
    const blocks = [...root.querySelectorAll('pre.lmx-highlight')];
    if (!blocks.length || !globalThis.crypto?.subtle) return 0;
    const words = say[lang] || say.en, programs = (await (await got('programs.json')).json())[lang] || {}; let count = 0;
    for (const pre of blocks) {
        const sum = [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(pre.textContent)))].slice(0, 8).map(b => b.toString(16).padStart(2, '0')).join(''), name = programs[sum];
        if (!name) continue;
        const button = made('button', { type: 'button', className: 'lmx-run-open' }, words.run);
        button.onclick = () => { button.hidden = true; button.after(panel(pre, name, words)); };
        pre.after(button); count++;
    }
    if (count && !document.getElementById('lmx-run-style')) document.head.append(made('style', { id: 'lmx-run-style' }, `.lmx-run, .lmx-run-open { margin: 0 0 1.42em; } .lmx-run textarea, .lmx-run pre { width: 100%; box-sizing: border-box; font: inherit; color: inherit; background: #061334; border: 1px solid #2a5a7a; border-radius: 4px; padding: 8px; margin: 0; tab-size: 4; } .lmx-run textarea { white-space: pre; resize: vertical; } .lmx-run pre { min-height: 3em; max-height: 24em; overflow: auto; white-space: pre-wrap; } .lmx-run-bar { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin: 8px 0; } .lmx-run button, .lmx-run-open { font: inherit; color: #eaffee; background: #0c5a2a; border: 1px solid #50ff66; border-radius: 4px; padding: 4px 12px; cursor: pointer; } .lmx-run button:disabled { opacity: .4; cursor: default; } .lmx-run-open[hidden] { display: none; }`));
    return count;
}
