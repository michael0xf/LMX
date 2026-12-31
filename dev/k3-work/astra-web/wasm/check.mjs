// Exercise the real graph and WASI imports with deterministic input.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import assert from 'node:assert/strict';
import {pathToFileURL} from 'node:url';

const {run} = await import(pathToFileURL(path.resolve(process.argv[2], 'device.mjs')));
const temp = fs.mkdtempSync(path.join(os.tmpdir(), 'lmx-panels-'));
try {
    const left = path.join(temp, 'left'), right = path.join(temp, 'right');
    fs.mkdirSync(path.join(left, 'folder'), {recursive: true});
    fs.mkdirSync(right);
    const name = 'Пример.txt', original = path.join(left, 'folder', name);
    const copied = path.join(right, name);
    fs.writeFileSync(original, 'Проверка\n\x1b[31m\nthird line');
    fs.symlinkSync(right, path.join(left, 'link'));
    for (let i = 0; i < 10; i++) fs.writeFileSync(path.join(left, 'item' + i), '');
    const commands = [
        {key: 0, height: 2}, 6, 5, 14, 13, 10, 2, 19, 2, 'esc', 20, 'esc', 20, 'yes',
        20, 'yes', 9, 10, 'esc', {key: 16, side: 0, index: 0}, 11, 6, 10, 18
    ];
    const frames = [];
    const status = await run([left, right], () => {
        if (!commands.length) return {key: 18};
        const next = commands.shift();
        return typeof next === 'object' ? next : {key: next};
    }, frame => {
        frames.push(frame);
        if (frames.length === 13) assert.ok(!fs.existsSync(copied));
    });
    assert.equal(status, 0);
    assert.equal(commands.length, 0);
    assert.equal(frames[1].panels[0].visible.length, 4);
    assert.equal(frames[2].panels[0].top, 8);
    assert.equal(frames[4].panels[0].focus, 2);
    assert.equal(frames[5].panels[0].focus, 0);
    assert.deepEqual(frames[6].panels[0].visible, ['../', name]);
    assert.deepEqual(frames[8].view.lines, ['Проверка', '?[31m']);
    assert.equal(frames[9].view.top, 1);
    assert.equal(frames[10].view, null);
    assert.match(frames[11].note, /Y \/ Esc/);
    assert.deepEqual(frames[14].panels[1].visible, [name]);
    assert.deepEqual(fs.readFileSync(copied), fs.readFileSync(original));
    assert.match(frames[16].note, /EEXIST/);
    assert.equal(frames[17].active, 1);
    assert.equal(frames[18].view.title, name);
    assert.equal(frames[20].active, 0);
    assert.equal(frames[20].panels[0].dir, fs.realpathSync(left));
    assert.equal(frames[21].panels[0].dir, fs.realpathSync(left));
    assert.match(frames[23].note, /regular file/);
    // Exercise the compiled renderer directly without a font server or a GUI.
    fs.writeFileSync(copied, 'ПР界a\n' + 'a'.repeat(7) + '界\nе\u0301X');
    const gui = [], events = [{key: 0, width: 880, height: 550}, {key: 16, x: 30, y: 33}, {key: 18}];
    await run([right, left], () => events.shift() || {key: 18}, f => gui.push(f), 'gui');
    assert.equal(gui[2].title, 'LMX Commander | ' + name);
    const {width, height, pixels} = gui[2];
    assert.equal(width, 880);
    assert.equal(height, 550);
    assert.equal(pixels.length, width * height * 4);
    const glyph = col => Array.from({length: 22}, (_, row) => {
        const offset = ((row + 22) * width + col * 10) * 4;
        return pixels.slice(offset, offset + 40);
    });
    assert.notDeepEqual(glyph(0), glyph(1)); // Distinct Cyrillic letters
    assert.notDeepEqual(glyph(0), glyph(5)); // Blank cell
    const tty = [], resized = [{key: 0, width: 8, height: 6}, {key: 10}, {key: 18}];
    await run([right, left], () => resized.shift() || {key: 18}, f => tty.push(f), 'tty');
    assert.match(tty[2].ansi, /ПР界a   /);
    assert.match(tty[2].ansi, /aaaaaaa /); // Wide character does not fit
    assert.match(tty[2].ansi, /е\u0301X      /); // Combining mark occupies zero columns
    console.log('WASM: shared hit testing, resize, Cyrillic bitmaps and UTF-8 cell widths passed');
    console.log('WASI: scrolling, columns, click, roots, viewer, safe copy, Tab and exit passed');
} finally {
    fs.rmSync(temp, {recursive: true, force: true});
}
