// node build.mjs <runner.wasm> <its lmx.lmx> <repository> <the folder to make> : what the button of the documents needs: button.mjs, worker.mjs, the packed module and text, the programs of
// ../examples and ../more in each language, and programs.json: for each language, the SHA-256 (16 digits) of a code block of html/*.md → the program that holds its lines whole, one after another
import crypto from 'node:crypto'; import fs from 'node:fs'; import path from 'node:path'; import zlib from 'node:zlib'; import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url)), [module, text, repo, out] = process.argv.slice(2), read = f => fs.readFileSync(path.join(here, f), 'utf8'), html = path.join(repo, 'html');
const plain = s => s.replace(/^import .*$/gm, '').replace(/^export /gm, ''), told = (s, at) => s.replace(/^( *# )(.*) \| (.*)$/gm, (all, sign, en, ru) => sign + (at ? ru : en));
fs.mkdirSync(path.join(out, 'programs'), { recursive: true });
fs.writeFileSync(path.join(out, 'button.mjs'), read('button.mjs')); fs.writeFileSync(path.join(out, 'worker.mjs'), ['../../wasm/wasi.mjs', '../../wasm/ready.mjs', '../worker.mjs'].map(f => plain(read(f))).join('\n'));
fs.writeFileSync(path.join(out, 'runner.wasm.gz'), zlib.gzipSync(fs.readFileSync(module), { level: 9 })); fs.writeFileSync(path.join(out, 'lmx.lmx.gz'), zlib.gzipSync(fs.readFileSync(text), { level: 9 }));
const programs = ['../examples', '../more'].flatMap(d => fs.readdirSync(path.join(here, d)).sort().flatMap(f => ['en', 'ru'].map((lang, i) => ({ lang, name: f.replace('.lm2', `.${lang}.lm2`), text: told(read(d + '/' + f), i) })))), named = { en: {}, ru: {} }, used = new Set();
for (const f of fs.readdirSync(html, { recursive: true }).filter(f => f.endsWith('.md') && !f.startsWith('operators' + path.sep)).sort()) {
    const lang = f.endsWith('.ru.md') ? 'ru' : 'en', page = fs.readFileSync(path.join(html, f), 'utf8').replace(/\r\n/g, '\n');
    for (const [, block] of page.matchAll(/^```(?:lmx|lm2)\b[^\n]*\n([^]*?)^```/gm)) {
        const one = block.trim() && programs.find(p => p.lang === lang && ('\n' + p.text).includes('\n' + block));
        if (one) { named[lang][crypto.createHash('sha256').update(block).digest('hex').slice(0, 16)] = one.name; used.add(one.name); }
    }
}
for (const p of programs) if (used.has(p.name)) fs.writeFileSync(path.join(out, 'programs', p.name), p.text);
fs.writeFileSync(path.join(out, 'programs.json'), JSON.stringify(named)); for (const l in named) console.log(l, Object.keys(named[l]).length, 'blocks:', Object.values(named[l]).join(' '));
for (const f of fs.readdirSync(out)) if (f !== 'programs') console.log(f, fs.statSync(path.join(out, f)).size);
