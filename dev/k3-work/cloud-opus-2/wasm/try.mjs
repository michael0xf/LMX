// node try.mjs <runner.wasm> <its lmx.lmx> <program> … : the programs one after another from one ready runner; LMX_STACK in the environment goes to them (system.c)
import fs from 'node:fs'; import { Ready } from './ready.mjs';
const [module, text, ...programs] = process.argv.slice(2), t0 = performance.now();
const ready = await Ready.made(await WebAssembly.compile(fs.readFileSync(module)), fs.readFileSync(text), process.env.LMX_STACK ? ['LMX_STACK=' + process.env.LMX_STACK] : []);
console.error(`ready in ${(performance.now() - t0).toFixed(0)} ms, ${ready.size / 1048576} MiB, ${(ready.bytes / 1048576).toFixed(0)} MiB of it kept`);
for (const p of programs) {
    const t = performance.now(); let code;
    try { code = ready.run({ '/p/program.lm2': fs.readFileSync(p) }, (b, f) => fs.writeSync(f, b)); } catch (e) { code = String(e.stack).split('\n').slice(0, 9).join('\n'); }
    console.error(`${p.split('/').pop()}: exit ${code}, ${(performance.now() - t).toFixed(0)} ms`);
}
