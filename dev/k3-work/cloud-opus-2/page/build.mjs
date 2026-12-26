// node build.mjs <runner.wasm> <its lmx.lmx> <the page to write> : one file that opens from a site and from a disk
import fs from 'node:fs'; import path from 'node:path'; import zlib from 'node:zlib'; import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url)), [module, text, made] = process.argv.slice(2), read = f => fs.readFileSync(path.join(here, f), 'utf8');
const plain = s => s.replace(/^import .*$/gm, '').replace(/^export /gm, ''), packed = f => zlib.gzipSync(fs.readFileSync(f), { level: 9 }).toString('base64');
const examples = fs.readdirSync(path.join(here, 'examples')).sort().map(f => { const program = read('examples/' + f), [, en, ru] = /^# (.*) \| (.*)$/m.exec(program); return { en, ru, program: program.slice(program.indexOf('\n') + 1) }; });
const parts = { EXAMPLES: JSON.stringify(examples).replace(/</g, '\\u003c'), WORKER: ['../wasm/wasi.mjs', '../wasm/ready.mjs', 'worker.mjs'].map(f => plain(read(f))).join('\n'), TEXT: packed(text), MODULE: packed(module), PAGE: read('page.mjs') };
for (const [name, part] of Object.entries(parts)) if (/<\/script|<!--/i.test(part)) throw new Error('a part would end its script: ' + name);
fs.writeFileSync(made, read('page.html').replace(/@([A-Z]+)@/g, (all, name) => parts[name]));
console.log(`${made}: ${fs.statSync(made).size} bytes; the module ${parts.MODULE.length}, the text ${parts.TEXT.length} of them`);
