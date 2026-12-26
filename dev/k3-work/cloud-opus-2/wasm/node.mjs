// The module in Node over wasi.mjs: node node.mjs <module.wasm> <the text beside it, lmx.lmx> <folder to write what it made> [<path in the module>=<file or folder of the host> …] -- <words of the start …>
// The folder /out of the module is written to the third argument. The last line of the standard error: the exit, the times, the memory.
import fs from 'node:fs'; import path from 'node:path'; import { System } from './wasi.mjs';
const [module, own, made, ...rest] = process.argv.slice(2), cut = rest.indexOf('--');
const files = { '/lmx.lmx': fs.readFileSync(own) };
const take = (at, from) => { if (fs.statSync(from).isDirectory()) for (const n of fs.readdirSync(from)) take(at + '/' + n, path.join(from, n)); else files[at] = fs.readFileSync(from); };
for (const pair of rest.slice(0, cut)) take(pair.slice(0, pair.indexOf('=')), pair.slice(pair.indexOf('=') + 1));
const system = new System({ args: ['/lmx', ...rest.slice(cut + 1)], files, out: (bytes, f) => fs.writeSync(f, bytes) });
system.folder('/out');
const t0 = performance.now(), compiled = await WebAssembly.compile(fs.readFileSync(module)), t1 = performance.now();
const instance = await WebAssembly.instantiate(compiled, system.imports);
let code;
try { code = system.start(instance); } catch (e) { console.error(String(e.stack).split('\n').slice(0, 12).join('\n')); code = 134; }
const t2 = performance.now();
for (const [at, node] of system.nodes) if (at.startsWith('/out/') && node.bytes) fs.writeFileSync(path.join(made, at.slice(5)), system.get(at));
console.error(`exit ${code}; compiled in ${(t1 - t0).toFixed(0)} ms; ran ${(t2 - t1).toFixed(0)} ms; memory ${instance.exports.memory.buffer.byteLength / 1048576} MiB`);
process.exitCode = code;
