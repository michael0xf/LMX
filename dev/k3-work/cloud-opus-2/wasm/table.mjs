// The table of the acceptance by the interpreter in the module: node --stack-size… table.mjs <runner.wasm> <its lmx.lmx> <repository> <prepared cases> <results.tsv> [--jobs N] [--seconds N] [case …]
// The prepared cases: <folder>/<case>/p as tools/lmx_dev/prepare_case.sh makes them (LMX_CASE_WAY=short); prepare.sh beside this file does it for the whole table.
// A line of the results: case, expected, verdict, exit, milliseconds, words. Verdicts: PASS; DIFF another exit; REFUSED the interpreter said in words that it does not run a form;
// TRAP the module stopped (its reason); TIME no end in the time given; TRANSLATOR a row that asks the translator (or the compiler of C) to refuse and has nothing for an interpreter.
import fs from 'node:fs'; import path from 'node:path'; import { Worker, isMainThread, parentPort, workerData } from 'node:worker_threads'; import { fileURLToPath } from 'node:url'; import { Ready } from './ready.mjs';

if (isMainThread) {
    const words = process.argv.slice(2), flag = (name, other) => { const i = words.indexOf(name); return i < 0 ? other : Number(words.splice(i, 2)[1]); };
    const jobs = flag('--jobs', 4), seconds = flag('--seconds', 30), [module, text, repo, cases, results, ...names] = words;
    const rows = fs.readFileSync(path.join(repo, 'tools/lmx_dev/acceptance_cases.tsv'), 'utf8').split(/\r?\n/).filter(l => l && l[0] !== '#').map(l => l.split('\t')).filter(r => !names.length || names.includes(r[0]));
    const said = [], queue = rows.slice(), data = { module: fs.readFileSync(module), text: fs.readFileSync(text), repo, cases };
    const tell = (row, verdict, exit, ms, why) => said.push([row[0], row[3], verdict, exit, ms, (why || '').replace(/\s+/g, ' ').trim().slice(0, 300)].join('\t'));
    const lane = () => new Promise(done => {
        let worker, clock, row;
        const next = () => {
            while ((row = queue.shift()) && /^(refused|cc):/.test(row[3])) tell(row, 'TRANSLATOR', '', '', '');
            if (!row) { worker.terminate(); return done(); }
            clock = setTimeout(() => { tell(row, 'TIME', '', seconds * 1000, ''); worker.removeAllListeners(); worker.terminate(); begin(); }, seconds * 1000);
            worker.postMessage(row);
        };
        const begin = () => {
            worker = new Worker(fileURLToPath(import.meta.url), { workerData: data, resourceLimits: { stackSizeMb: 48, maxOldGenerationSizeMb: 2048 } });
            worker.on('message', m => { if (m.ready) return next(); clearTimeout(clock); tell(row, m.verdict, m.exit, m.ms, m.why); next(); });
            worker.on('error', e => { clearTimeout(clock); if (row) tell(row, 'TRAP', '', '', 'the lane itself: ' + e.message); begin(); });
        };
        begin();
    });
    await Promise.all(Array.from({ length: jobs }, lane));
    said.sort();
    fs.writeFileSync(results, said.join('\n') + '\n');
    const count = {};
    for (const l of said) { const v = l.split('\t')[2]; count[v] = (count[v] || 0) + 1; }
    console.log(said.length, 'rows:', JSON.stringify(count));
} else {
    const { module, text, repo, cases } = workerData, words = new TextDecoder();
    const listed = d => fs.readdirSync(path.join(repo, d)).filter(n => n.endsWith('.lm2')).sort().map(n => d + '/' + n);
    const modules = [...listed('lmx-dev/kernel-3/kernel'), ...listed('lmx-dev/kernel-3/tests')].join(';');
    const ready = await Ready.made(new WebAssembly.Module(module), text, ['LMX_KERNEL_TEST_ROOT=/repo', 'LMX_KERNEL_TEST_MODULES=' + modules, 'LMX_KERNEL_TEST_OUT=/built', 'LMX_STACK=4194304']);
    const take = (files, at, from) => { for (const e of fs.readdirSync(from, { withFileTypes: true })) if (e.isDirectory()) take(files, at + '/' + e.name, path.join(from, e.name)); else files[at + '/' + e.name] = fs.readFileSync(path.join(from, e.name)); return files; };
    parentPort.on('message', row => {
        const files = take({ '/built/.': '' }, '/p', path.join(cases, row[0], 'p')), t = performance.now();
        const heard = { 1: '', 2: '' };
        let exit, why = '', verdict;
        // the program stands in the root of the repository, as the driver of the table starts it
        const missing = asked => {
            const from = path.join(repo, asked.startsWith('/repo') ? asked.slice(5) : asked), system = ready.system;
            let is; try { is = fs.statSync(from); } catch { return undefined; }
            if (!is.isDirectory()) { const bytes = new Uint8Array(fs.readFileSync(from)); const node = { bytes, size: bytes.length }; if (system) system.nodes.set(asked, node); return node; }
            const node = { folder: true };
            if (system) { system.nodes.set(asked, node); for (const n of fs.readdirSync(from)) if (!system.nodes.has(asked + '/' + n)) system.nodes.set(asked + '/' + n, fs.statSync(path.join(from, n)).isDirectory() ? { folder: true } : { bytes: new Uint8Array(0), size: 0, unread: 1 }); }
            return node;
        };
        try { exit = ready.run(files, (b, f) => { if (heard[f].length < 1e6) heard[f] += words.decode(b); }, undefined, missing); } catch (e) { exit = 134; why = e.message; }
        const ms = Math.round(performance.now() - t), stopped = /the program stops: the interpreter does not run this:\n(.*)/.exec(heard[2]);
        const wanted = row[3] === 'abort' ? 134 : row[3].startsWith('two:') ? 0 : Number(row[3].replace('path:', ''));
        if (stopped) { verdict = 'REFUSED'; why = stopped[1]; }
        else if (exit === wanted) verdict = 'PASS';
        else { verdict = why ? 'TRAP' : 'DIFF'; why = (why + ' | ' + heard[2].slice(-200) + ' | ' + heard[1].slice(-200)); }
        parentPort.postMessage({ verdict, exit, ms, why });
    });
    parentPort.postMessage({ ready: 1 });
}
