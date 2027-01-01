// Drive real panels through the same host events as the interactive clients.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import assert from 'node:assert/strict';
import {pathToFileURL} from 'node:url';

const root = path.resolve(process.argv[2]);
const {run} = await import(pathToFileURL(path.join(root, 'device.mjs')));
const {input} = await import(pathToFileURL(path.join(root, 'screen.mjs')));
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'lmx-system-'));
const left = path.join(tmp, 'left'), right = path.join(tmp, 'right');
const words = text => Array.from(text, c => input(c, c));
async function drive(...keys) {
    const frames = [];
    const status = await run([left,right], () => {
        const k = keys.shift() ?? 'stop';
        return typeof k === 'object' ? k : {key: k};
    }, f => frames.push(f));
    assert.equal(status, 0);
    assert.equal(keys.length, 0);
    return frames;
}
try {
    fs.mkdirSync(left);
    fs.mkdirSync(right);
    const file = path.join(left, 'файл');
    await drive('new', ...words('файл'), 10);
    assert.equal(fs.readFileSync(file, 'utf8'), '');
    await drive('edit', ...words('qwerty'), 10, ...words('Привет!'), 11, 17);
    assert.equal(fs.readFileSync(file, 'utf8'), 'qwerty\nПривет');
    await drive('edit', ...words('Oops'), 'esc', 'yes');
    assert.equal(fs.readFileSync(file,'utf8'), 'qwerty\nПривет');
    await drive('rename', ...words('.txt'), 10);
    assert(!fs.existsSync(file));
    await drive('move', 10);
    const dest = path.join(right, 'файл.txt');
    assert.equal(fs.readFileSync(dest, 'utf8'), 'qwerty\nПривет');
    assert(!fs.existsSync(file + '.txt'));
    fs.writeFileSync(file + '.txt', 'different');
    const blocked = await drive('move', 10, 'esc');
    assert.match(blocked[2].view.status, /EEXIST/);
    assert.equal(fs.readFileSync(dest,'utf8'), 'qwerty\nПривет');
    assert.equal(fs.readFileSync(file + '.txt','utf8'), 'different');
    const info = await drive('info', 'esc');
    assert.match(info[1].view.lines.join(' '), /9 bytes/);
    if (fs.existsSync(path.join(root,'abi/full/libraries.wasm'))) {
        assert.match(info[1].view.lines.join(' '), /CRC32 [0-9A-F]{8}/);
        const query = await drive('sql', ...words('select 6 * 7'), 10, 'esc');
        assert.equal(query.at(-2).view.lines[1], '42');
    }
    await drive('remove','esc');
    assert(fs.existsSync(file + '.txt'));
    await drive('remove','yes');
    assert(!fs.existsSync(file + '.txt'));
    await drive('mkdir', ...words('../outside'), 10, 'esc');
    assert(!fs.existsSync(path.join(tmp,'outside')));
    await drive('mkdir', ...words('dir'), 10);
    assert(fs.statSync(path.join(left,'dir')).isDirectory());
    await drive('remove','yes');
    assert(!fs.existsSync(path.join(left,'dir')));
    fs.symlinkSync(dest, file);
    await drive('edit', 'remove','yes');
    assert(fs.lstatSync(file).isSymbolicLink());
    assert.equal(fs.readFileSync(dest,'utf8'), 'qwerty\nПривет');
    console.log('PASS: create, UTF-8 edit, cancel, rename, move, collision, info, delete, roots and symlinks.');
} finally {
    fs.rmSync(tmp, {recursive:true, force:true});
}
