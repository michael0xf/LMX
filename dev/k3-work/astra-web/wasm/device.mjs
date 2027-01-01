// The host owns directory entries, the viewer and file I/O. The LMX graph
// controls focus, scrolling, navigation and selection in the two panels.
import fs from 'node:fs';
import path from 'node:path';
import { isMainThread, parentPort, receiveMessageOnPort, workerData } from 'node:worker_threads';
import { screen } from './screen.mjs';
import { System } from './wasi.mjs';

import {checked, clean, regular, operation, edit} from './files.mjs';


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
    let active, rows = 20, note = '', viewer, pending, dialog;
    const panels = [];

    const moduleURL = new URL('./abi/full/libraries.mjs', import.meta.url);
    const libs = fs.existsSync(moduleURL) && await (await import(moduleURL)).openLibraries();
    function info(page, entry) {
        const lines = ['LMX Commander · wasm32-wasi · Node ' + process.versions.node];
        if (libs) lines.push('SQLite ' + libs.sqliteVersion() + '   zlib ' + libs.zlibVersion(),
            'WASM library functions: ' + libs.functions);
        if (entry?.isFile()) {
            const file = regular(page, entry);
            const stat = fs.statSync(file);
            lines.push('', label(entry), stat.size + ' bytes', 'Modified ' + stat.mtime.toISOString());
            if (libs && stat.size <= 8 * 1024 * 1024) {
                const bytes = fs.readFileSync(file);
                lines.push('CRC32 ' + (libs.crc32(bytes) >>> 0).toString(16).padStart(8, '0').toUpperCase());
            }
        }
        return {title: 'Information', top: 0, lines};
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
        if (key === 'stop') return 18;
        if (dialog) {
            try {
                delete dialog.error;
                const done = dialog.handle(command);
                if (!done) return 0;
                dialog = null;
                note = clean(done.message);
                return done.refresh ? 12 : 0;
            } catch (error) {
                dialog.error = clean(error.message);
                return 0;
            }
        }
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
        const page = pages[active], entry = page.entries[panels[active].focus];
        if (key === 'help') {
            viewer = {title: 'LMX Commander', top: 0, lines: [
                'Tab  Switch panel       Enter  Open       Backspace  Parent',
                'F2  Root   F3  View   F4  Edit UTF-8    Shift+F4  New file',
                'F5  Copy   F6  Move   Shift+F6  Rename   F7  New folder',
                'F8  Delete a file or empty folder       F9  File info / CRC32',
                'Shift+F9  SQL query in an in-memory SQLite database (Full)',
                'R  Refresh     F10  Quit     Esc  Cancel / close',
                'Editor: F2 or Ctrl+S saves. Esc cancels. Home / End move within a line.',
                'Moves and copies never overwrite existing files.'
            ]};
            return 0;
        }
        if (key === 'sql') {
            if (!libs) throw Error('SQL requires abi/full/libraries.wasm');
            dialog = edit('SQLite · :memory:', '', query => {
                const {columns, rows, truncated} = libs.sql(query);
                const show = row => clean(row.map(value => value ?? 'NULL').join('  |  '));
                viewer = {title: 'SQLite · ' + clean(query), top: 0, lines: [
                    show(columns), ...rows.map(show), rows.length + (truncated ? '+ rows' : ' rows')
                ]};
                return '';
            });
            return 0;
        }
        if (key === 'info') { viewer = info(page, entry); return 0; }
        if (['new', 'edit', 'move', 'rename', 'mkdir', 'remove'].includes(key)) {
            dialog = operation(key, page, entry, pages[1 - active]);
            return 0;
        }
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
            const view = dialog ? dialog.render(rows, output?.width || 80) : viewer && {title: viewer.title, top: viewer.top,
                lines: viewer.lines.slice(viewer.top, viewer.top + rows)};
            if (dialog?.error) view.status = dialog.error;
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
