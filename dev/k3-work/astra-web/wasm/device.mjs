// The host owns directory entries, the viewer and file I/O. The LMX graph
// controls focus, scrolling, navigation and selection in the two panels.
import fs from 'node:fs';
import path from 'node:path';
import { isMainThread, parentPort, receiveMessageOnPort, workerData } from 'node:worker_threads';
import { screen } from './screen.mjs';
import { System } from './wasi.mjs';

const clean = text => text.replace(/[\u0000-\u001f\u007f-\u009f\u202a-\u202e\u2066-\u2069]/gu, '?');
const local = name => fs.readFileSync(new URL(name, import.meta.url));
const label = e => clean(e.name) + (e.isDirectory() ? '/' : e.isSymbolicLink() ? '@' : '');
const byName = (a, b) => Number(b.isDirectory()) - Number(a.isDirectory()) || a.name.localeCompare(b.name);

export async function run(roots, receive, display, mode) {
    const pages = roots.map(root => {
        const dir = fs.realpathSync(root);
        if (!fs.statSync(dir).isDirectory()) throw Error('Not a directory: ' + clean(root));
        return {root: dir, dir, entries: []};
    });
    const system = new System({args: ['/lmx'], files: {'/lmx.lmx': local('lmx.lmx')},
        out: (bytes, fd) => fs.writeSync(fd, bytes)});
    let active, rows = 20, note = '', viewer, pending;
    const panels = [];

    function checked(page, file) {
        // Keep navigation inside each starting directory. Do not follow links.
        if (fs.realpathSync(file) !== file || path.relative(page.root, file).split(path.sep)[0] === '..')
            throw Error('Outside the panel root or a symbolic link');
        return file;
    }
    function regular(page, entry) {
        if (!entry?.isFile()) throw Error('Select a regular file');
        const file = checked(page, path.join(page.dir, entry.name));
        if (!fs.lstatSync(file).isFile()) throw Error('Not a regular file');
        return file;
    }
    function preview(page, entry) {
        const file = regular(page, entry);
        const fd = fs.openSync(file, fs.constants.O_RDONLY | fs.constants.O_NOFOLLOW | fs.constants.O_NONBLOCK);
        try {
            const bytes = Buffer.alloc(256 * 1024);
            const count = fs.readSync(fd, bytes);
            const truncated = fs.fstatSync(fd).size > count;
            viewer = {title: label(entry) + (truncated ? ' (first 256 KiB)' : ''), top: 0,
                lines: bytes.toString('utf8', 0, count).replaceAll('\t', '    ').split(/\r?\n/).map(clean)};
        } finally { fs.closeSync(fd); }
    }
    function list(side, index) {
        const page = pages[side];
        let dir = page.dir;
        if (index === -3) dir = page.root;
        if (index === -2 && dir !== page.root) dir = path.dirname(dir);
        if (index >= 0) {
            const entry = page.entries[index];
            if (!entry.isDirectory()) { preview(page, entry); return -1; }
            dir = path.join(dir, entry.name);
        }
        const entries = fs.readdirSync(checked(page, dir), {withFileTypes: true}).sort(byName);
        if (dir !== page.root) entries.unshift({name: '..', isDirectory: () => true, isFile: () => false});
        Object.assign(page, {dir, entries});
        return entries.length;
    }
    function action(key, side, index) {
        const page = pages[side], entry = page.entries[index];
        if (key === 19) preview(page, entry);
        if (key === 20) {
            regular(page, entry);
            const other = pages[1 - side];
            pending = {page, entry, other};
            note = 'Copy ' + label(entry) + ' to ' + clean(other.dir) + '?  Y / Esc';
        }
        return 0;
    }
    function event(sidePtr, indexPtr) {
        let command = receive();
        if (output && command.x !== undefined) command = output.click(command, panels, rows, viewer);
        const {key, side = -1, index = -1, width, height} = command;
        if (height) rows = output ? output.resize(width, height) : Math.min(200, Math.max(1, height));
        if (key === 18) return 18;
        if (pending) {
            if (key === 0) return 0;
            const {page, entry, other} = pending;
            pending = null;
            note = '';
            if (key === 'yes') {
                const dest = path.join(checked(other, other.dir), entry.name);
                fs.copyFileSync(regular(page, entry), dest, fs.constants.COPYFILE_EXCL);
                note = 'Copied ' + label(entry);
                return 12;
            }
            return 0;
        }
        note = '';
        if (viewer) {
            const last = Math.max(0, viewer.lines.length - rows);
            if (key === 'esc' || key === 11 || key === 19) viewer = null;
            else {
                const motion = [0, -1, 1, -rows, rows, -Infinity, Infinity, -3, 3];
                viewer.top = Math.max(0, Math.min(last, viewer.top + (motion[key] || 0)));
            }
            return 0;
        }
        if (key === 'esc') return 18;
        system.view.setInt32(sidePtr, side, true);
        system.view.setInt32(indexPtr, index, true);
        return Number.isInteger(key) ? key : 0;
    }
    function protect(fn, failure) {
        return (...args) => {
            try { return fn(...args); }
            catch (e) { note = clean(e.message); return failure; }
        };
    }
    const device = {
        open: () => 1, rows: () => rows, close() {},
        begin(side) { active = side; },
        draw(side, top, focus) {
            const {dir, entries} = pages[side];
            panels[side] = {dir: clean(dir), count: entries.length, top, focus,
                visible: entries.slice(top, top + rows * 2).map(label)};
        },
        end() {
            const view = viewer && {title: viewer.title, top: viewer.top,
                lines: viewer.lines.slice(viewer.top, viewer.top + rows)};
            const frame = {active, panels: [...panels], rows, view, note};
            display(output ? output.draw(frame) : frame);
        },
        list: protect(list, -1), action: protect(action, 0), event: protect(event, 0)
    };
    const {instance} = await WebAssembly.instantiate(local('lmx.wasm'), {...system.imports, panels: device});
    const output = mode && screen(instance.exports, mode === 'gui');
    return system.start(instance);
}

// WASI imports are synchronous. Only the worker running the module blocks.
// A counter lets the parent queue more than one keystroke before a redraw.
if (!isMainThread) {
    const {roots, count, mode} = workerData;
    function receive() {
        while (!Atomics.load(count, 0)) Atomics.wait(count, 0, 0);
        Atomics.sub(count, 0, 1);
        return receiveMessageOnPort(parentPort).message;
    }
    process.exitCode = await run(roots, receive, frame =>
        parentPort.postMessage(frame, frame.pixels ? [frame.pixels.buffer] : []), mode);
    parentPort.close();
}
