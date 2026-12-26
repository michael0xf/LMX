// node build.mjs <runner.wasm> <its lmx.lmx> <the page to write> : one file that opens from a site and from a disk
import fs from 'node:fs'; import path from 'node:path'; import zlib from 'node:zlib'; import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url)), [module, text, made] = process.argv.slice(2), read = f => fs.readFileSync(path.join(here, f), 'utf8');
const plain = s => s.replace(/^import .*$/gm, '').replace(/^export /gm, ''), packed = f => zlib.gzipSync(fs.readFileSync(f), { level: 9 }).toString('base64');
// the first line of an example is its name; a line `# in English | по-русски` goes to each language as its own
const told = (text, at) => text.replace(/^( *# )(.*) \| (.*)$/gm, (all, sign, en, ru) => sign + (at ? ru : en));
const examples = fs.readdirSync(path.join(here, 'examples')).sort().map(f => { const text = read('examples/' + f), one = at => { const t = told(text, at), cut = t.indexOf('\n'); return { name: t.slice(2, cut), program: t.slice(cut + 1) }; }; return { en: one(0), ru: one(1) }; });
const parts = { EXAMPLES: JSON.stringify(examples).replace(/</g, '\\u003c'), WORKER: ['../wasm/wasi.mjs', '../wasm/ready.mjs', 'worker.mjs'].map(f => plain(read(f))).join('\n'), TEXT: packed(text), MODULE: packed(module), PAGE: read('page.mjs') };
for (const [name, part] of Object.entries(parts)) if (/<\/script|<!--/i.test(part)) throw new Error('a part would end its script: ' + name);
fs.writeFileSync(made, read('page.html').replace(/@([A-Z]+)@/g, (all, name) => parts[name]));
console.log(`${made}: ${fs.statSync(made).size} bytes; the module ${parts.MODULE.length}, the text ${parts.TEXT.length} of them`);
