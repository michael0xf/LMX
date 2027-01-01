// Node file operations shared by the terminal, X11 and Tk front ends.
import fs from 'node:fs';
import path from 'node:path';
import {randomUUID} from 'node:crypto';

export const clean = text => text.replace(/[\u0000-\u001f\u007f-\u009f\u202a-\u202e\u2066-\u2069]/gu, '?');
export function checked(page, file) {
    const rel = path.relative(page.root, file);
    if (path.isAbsolute(rel) || rel.split(path.sep)[0] === '..' || fs.realpathSync(file) !== file)
        throw Error('Outside the panel root or a symbolic link');
    return file;
}
export function regular(page, entry) {
    if (!entry?.isFile()) throw Error('Select a regular file');
    const file = checked(page, path.join(page.dir, entry.name));
    if (!fs.lstatSync(file).isFile()) throw Error('Not a regular file');
    return file;
}
function child(page, name) {
    if (!name || name === '.' || name === '..' || /[\\/]/u.test(name) || clean(name) !== name ||
        (process.platform === 'win32' && name.includes(':'))) throw Error('Enter one filename');
    return path.join(checked(page, page.dir), name);
}
function readText(page, entry) {
    const file = regular(page, entry);
    const fd = fs.openSync(file, fs.constants.O_RDONLY | fs.constants.O_NOFOLLOW | fs.constants.O_NONBLOCK);
    try {
        const stat = fs.fstatSync(fd);
        if (!stat.isFile() || stat.size > 4 * 1024 * 1024) throw Error('Editor supports files up to 4 MiB');
        const bytes = fs.readFileSync(fd);
        if (bytes.includes(0)) throw Error('Binary file');
        const text = new TextDecoder('utf-8', {fatal: true, ignoreBOM: true}).decode(bytes);
        return {text, file, stat};
    } finally { fs.closeSync(fd); }
}
function snapshot(page, entry) {
    if (!entry || entry.name === '..' || !(entry.isDirectory() || entry.isFile()))
        throw Error('Select a file or an empty directory');
    const file = checked(page, child(page, entry.name));
    const before = fs.lstatSync(file, {bigint: true});
    return () => {
        const stat = fs.lstatSync(checked(page, file), {bigint: true});
        if (stat.ino !== before.ino || stat.dev !== before.dev || stat.ctimeNs !== before.ctimeNs)
            throw Error('Item changed. Refresh the panel.');
        return file;
    };
}
function writeExclusive(file, content, mode) {
    const fd = fs.openSync(file, 'wx', mode);
    try {
        fs.writeFileSync(fd, content);
        fs.fsyncSync(fd);
    } catch (error) {
        try { fs.unlinkSync(file); } catch {}
        throw error;
    } finally { fs.closeSync(fd); }
}
function save(page, entry, original, text) {
    if (original.text === text) return;
    const {file, stat} = original;
    const tmp = child(page, '.lmx-' + randomUUID());
    writeExclusive(tmp, text, stat.mode & 0o777);
    try {
        const now = readText(page, entry);
        if (stat.ino !== now.stat.ino || stat.dev !== now.stat.dev || now.text !== original.text)
            throw Error('File changed on disk. Save cancelled.');
        fs.renameSync(tmp, file);
    } finally {
        try { fs.unlinkSync(tmp); } catch (error) { if (error.code !== 'ENOENT') throw error; }
    }
}

// Keep the document as Unicode code points. Preserve existing CRLFs and BOM.
export function edit(title, initial, commit, multiline = false) {
    const chars = Array.from(initial);
    let at = multiline ? 0 : chars.length, scroll = 0, changed = false, discard = false;
    const start = pos => pos === 0 ? 0 : chars.lastIndexOf('\n', pos - 1) + 1;
    function end(pos) {
        const next = chars.indexOf('\n', pos);
        return next < 0 ? chars.length : next - Number(chars[next - 1] === '\r');
    }
    function replace(n, value = '') {
        const insert = Array.from(value);
        chars.splice(at, n, ...insert);
        at += insert.length;
        changed = true;
    }
    return {
        handle({key, text}) {
            if (discard) {
                if (key === 0 && !text) return;
                discard = false;
                if (key === 'yes') return {message: 'Discarded'};
                return;
            }
            if (key === 'esc' || (key === 18 && !text)) {
                if (!multiline || !changed) return {message: ''};
                discard = true;
            } else if ((key === 10 && !multiline) || key === 17 || key === 'save') {
                return {message: commit(chars.join('')), refresh: true};
            } else if (text && clean(text) === text) replace(0, text);
            else if (key === 10 && multiline) replace(0, initial.includes('\r\n') ? '\r\n' : '\n');
            else if (key === 9 && multiline) replace(0, '\t');
            else if (key === 11 && at > 0) {
                const n = chars[at - 1] === '\n' && chars[at - 2] === '\r' ? 2 : 1;
                at -= n;
                replace(n);
            } else if (key === 'delete' && at < chars.length)
                replace(chars[at] === '\r' && chars[at + 1] === '\n' ? 2 : 1);
            else if (key === 13 && at > 0) at -= chars[at - 1] === '\n' && chars[at - 2] === '\r' ? 2 : 1;
            else if (key === 14 && at < chars.length) at += chars[at] === '\r' && chars[at + 1] === '\n' ? 2 : 1;
            else if (key === 5) at = start(at);
            else if (key === 6) at = end(at);
            else if (key === 1 || key === 2) {
                const current = start(at), next = chars.indexOf('\n', at) + 1;
                const dest = key === 1 ? start(Math.max(0, current - 1)) : next;
                if (key === 1 ? current : next) at = Math.min(end(dest), dest + at - current);
            }
        },
        render(rows, width) {
            const lines = chars.join('').split(/\r?\n/);
            const row = chars.slice(0, at).filter(c => c === '\n').length;
            const col = at - start(at);
            const line = Array.from(lines[row]);
            line.splice(col, 0, '│');
            lines[row] = line.slice(Math.max(0, col - Math.max(1, width - 4))).join('');
            scroll = Math.max(0, Math.min(row, Math.max(scroll, row + 1 - rows)));
            return {title, top: scroll, lines: lines.slice(scroll, scroll + rows).map(s => clean(s.replaceAll('\t','    '))),
                status: discard ? 'Discard changes?  Y / Esc' : 'Line ' + (row + 1) + ', column ' + (col + 1) + (changed ? ' *' : ''),
                hint: multiline ? 'F2 Save   Esc Cancel' : 'Enter Confirm   Esc Cancel'};
        }
    };
}

export function operation(key, page, entry, other) {
    if (key === 'edit') {
        const original = readText(page, entry);
        return edit('Edit ' + clean(entry.name), original.text, text => {
            save(page, entry, original, text);
            return 'Saved ' + entry.name;
        }, true);
    }
    if (key === 'new' || key === 'mkdir') {
        const dir = key === 'mkdir';
        return edit(dir ? 'New directory' : 'New file', '', name => {
            const file = child(page, name);
            if (dir) fs.mkdirSync(file);
            else writeExclusive(file, '', 0o666);
            return 'Created ' + name;
        });
    }
    const current = snapshot(page, entry);
    if (key === 'remove') {
        return {
            handle({key}) {
                if (key === 'yes') {
                    if (entry.isDirectory()) fs.rmdirSync(current());
                    else fs.unlinkSync(current());
                    return {message: 'Deleted ' + entry.name, refresh: true};
                }
                if (key !== 0) return {message: ''};
            },
            render() { return {title: 'Delete', lines: [clean(entry.name)], top: 0,
                status: 'Permanently delete this item?', hint: 'Y Confirm   Esc Cancel'}; }
        };
    }
    if (!entry.isFile()) throw Error('Select a regular file');
    const target = key === 'rename' ? page : other;
    return edit((key === 'rename' ? 'Rename in ' : 'Move to ') + clean(target.dir), entry.name, name => {
        const dest = child(target, name), source = current();
        if (source === dest) return 'Unchanged';
        // Exclusive destination. Never replace an existing file on move.
        fs.copyFileSync(source, dest, fs.constants.COPYFILE_EXCL);
        fs.unlinkSync(current());
        return 'Moved ' + name;
    });
}
