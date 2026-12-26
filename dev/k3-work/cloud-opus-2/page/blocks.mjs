// Which code blocks of the site's documents are programs that run as they stand: node --stack-size=60000 blocks.mjs <runner.wasm> <its lmx.lmx> <repository> <results.tsv> [--jobs N] [--seconds N]
// Every ```lmx block of html/*.md, html/textbook, html/reading and html/language* once (the reference of operators, html/operators, has declarations and no actions). A line of the results:
// file:line of the first place, the number of places, the verdict, the exit, the first 16 digits of the SHA-256 of the block's text, the words.
// Verdicts: RUNS it came to its end and wrote something; SILENT it came to its end and wrote nothing; REFUSED the kernel refused in words; TRAP the module stopped; TIME no end in the seconds.
import crypto from 'node:crypto'; import fs from 'node:fs'; import path from 'node:path'; import { Worker, isMainThread, parentPort, workerData } from 'node:worker_threads'; import { fileURLToPath } from 'node:url'; import { Ready } from '../wasm/ready.mjs';

if (isMainThread) {
    const words = process.argv.slice(2), flag = (name, other) => { const i = words.indexOf(name); return i < 0 ? other : Number(words.splice(i, 2)[1]); };
    const jobs = flag('--jobs', 4), seconds = flag('--seconds', 8), [module, text, repo, results] = words, html = path.join(repo, 'html'), blocks = new Map();
    for (const f of fs.readdirSync(html, { recursive: true }).filter(f => f.endsWith('.md') && !f.startsWith('operators' + path.sep)).sort()) {
        const page = fs.readFileSync(path.join(html, f), 'utf8').replace(/\r\n/g, '\n');
        for (const m of page.matchAll(/^( *)```(?:lmx|lm2)\b[^\n]*\n([^]*?)^ *```/gm)) {
            const program = m[1] ? m[2].replace(new RegExp('^' + m[1], 'gm'), '') : m[2], held = blocks.get(program);
            if (held) held.places++; else blocks.set(program, { at: `${f}:${page.slice(0, m.index).split('\n').length}`, places: 1, program });
        }
    }
    const queue = [...blocks.values()], lines = [], count = {}, data = { module: await WebAssembly.compile(fs.readFileSync(module)), text: fs.readFileSync(text) };
    const tell = (b, verdict, exit, why) => { count[verdict] = (count[verdict] || 0) + 1; lines.push([b.at, b.places, verdict, exit, crypto.createHash('sha256').update(b.program).digest('hex').slice(0, 16), JSON.stringify(why.slice(0, 200))].join('\t')); };
    await Promise.all(Array.from({ length: jobs }, () => new Promise(done => {
        let clock, block;
        const begin = () => {
            const worker = new Worker(fileURLToPath(import.meta.url), { workerData: data, resourceLimits: { stackSizeMb: 48, maxOldGenerationSizeMb: 2048 } });
            const next = () => { block = queue.shift(); if (!block) { worker.terminate(); return done(); } clock = setTimeout(() => { tell(block, 'TIME', '', ''); worker.removeAllListeners(); worker.terminate(); begin(); }, seconds * 1000); worker.postMessage(block.program); };
            worker.on('message', m => { if (!m.ready) { clearTimeout(clock); tell(block, m.verdict, m.exit, m.why); } next(); });
            worker.on('error', e => { clearTimeout(clock); if (block) tell(block, 'TRAP', '', 'the lane itself: ' + e.message); begin(); });
        };
        begin();
    })));
    fs.writeFileSync(results, lines.sort().join('\n') + '\n'); console.log(blocks.size, 'blocks:', count); process.exit(0);
} else {
    const ready = await Ready.made(workerData.module, workerData.text, ['LMX_STACK=4194304']);
    parentPort.on('message', program => {
        const words = new TextDecoder(); let said = '', exit = '', verdict;
        try { exit = ready.run({ '/p/program.lm2': program }, b => { said += words.decode(b, { stream: true }); }); verdict = ready.refused ? 'REFUSED' : said ? 'RUNS' : 'SILENT'; } catch (e) { verdict = 'TRAP'; said += String(e.message); }
        parentPort.postMessage({ verdict, exit, why: said });
    });
    parentPort.postMessage({ ready: 1 });
}
