// The system under lmx.wasm: the calls of WASI preview 1 that the module imports, over files in memory. The page and the checks in Node use this one text.
// A path is absolute, `/` is the one open folder (descriptor 3). What is not here answers ENOSYS when it is called, and does not stop the start.
const NOTEMPTY = 55, BUSY = 10, FBIG = 22, OK = 0, BADF = 8, EXIST = 20, INVAL = 28, ISDIR = 31, NOENT = 44, NOSYS = 52, NOTDIR = 54;
const text = new TextEncoder(), words = new TextDecoder();
export class Exit { constructor(code) { this.code = code; } }

export class System {
    // args: the words of the start; files: { path: string | Uint8Array }; self: the path of the running binary, which /proc/self/exe names;
    // out(bytes, descriptor): what the program writes to 1 and 2; input: the bytes of the standard input
    constructor(given) { this.begin(given); }
    // the same system for another start: nothing of the one before stays
    begin({ args, files = {}, self = '/lmx', out, input = new Uint8Array(0), env = [] }) {
        this.args = args.map(a => text.encode(a + '\0'));
        this.env = env.map(a => text.encode(a + '\0'));
        this.out = out;
        this.nodes = new Map([['/', { folder: true }]]);
        for (const [path, held] of Object.entries(files)) this.put(path, held);
        this.put('/proc/self/exe', '');
        this.nodes.set('/proc/self/exe', { link: text.encode(self) });
        this.open = new Map([[0, { input, at: 0 }], [1, {}], [2, {}], [3, { path: '/', node: this.nodes.get('/') }]]);
    }
    put(path, held) {
        const bytes = typeof held === 'string' ? text.encode(held) : held;
        for (let at = path.indexOf('/', 1); at > 0; at = path.indexOf('/', at + 1))
            if (!this.nodes.has(path.slice(0, at))) this.nodes.set(path.slice(0, at), { folder: true });
        this.nodes.set(path, { bytes, size: bytes.length });
    }
    folder(path) { this.put(path + '/.', ''); this.nodes.delete(path + '/.'); }
    // the node at a path; `missing(path)`, where the host sets it, may supply one that is not there (the checks give the files of the repository so)
    at(path) { const n = this.nodes.get(path); return n && !n.unread ? n : this.missing ? this.missing(path) || n : n; }
    get(path) { const n = this.nodes.get(path); return n && n.bytes ? n.bytes.subarray(0, n.size) : undefined; }
    start(instance) {
        this.memory = instance.exports.memory;
        try { instance.exports._start(); return 0; } catch (e) { if (e instanceof Exit) return e.code; throw e; }
    }
    get view() { return new DataView(this.memory.buffer); }
    bytes(at, count) { return new Uint8Array(this.memory.buffer, at, count); }
    path(base, at, count) {
        const parts = [];
        const said = words.decode(this.bytes(at, count).slice());
        for (const part of ((said[0] === '/' ? '' : this.open.get(base).path) + '/' + said).split('/'))
            if (part === '..') parts.pop(); else if (part !== '' && part !== '.') parts.push(part);
        return '/' + parts.join('/');
    }
    list(all, at, bytes) {
        const v = this.view;
        for (const one of all) { v.setUint32(at, bytes, true); this.bytes(bytes, one.length).set(one); at += 4; bytes += one.length; }
        return OK;
    }
    sizes(all, count, bytes) {
        this.view.setUint32(count, all.length, true);
        this.view.setUint32(bytes, all.reduce((n, a) => n + a.length, 0), true);
        return OK;
    }
    stat(node, at) {
        this.bytes(at, 64).fill(0);
        this.view.setUint8(at + 16, node.folder ? 3 : node.link ? 7 : node.bytes ? 4 : 2);
        this.view.setBigUint64(at + 24, 1n, true);
        this.view.setBigUint64(at + 32, BigInt(node.size || 0), true);
        return OK;
    }
    get imports() {
        const s = this, held = f => s.open.get(f);
        const parent = path => s.nodes.get(path.slice(0, path.lastIndexOf('/')) || '/');
        const children = path => Array.from(s.nodes.keys()).filter(key => key.startsWith(path + '/'));
        function position(op, f, parts, count, offset, got) {
            const h = held(f);
            if (!h?.node) return h ? 70 : BADF;
            const n = Number(offset);
            if (!Number.isSafeInteger(n) || n < 0) return INVAL;
            const before = h.at, append = h.append;
            h.at = n;
            h.append = false;
            try { return op(f, parts, count, got); }
            finally { h.at = before; h.append = append; }
        }
        const calls = {
            args_get: (at, bytes) => s.list(s.args, at, bytes),
            args_sizes_get: (count, bytes) => s.sizes(s.args, count, bytes),
            environ_get: (at, bytes) => s.list(s.env, at, bytes),
            environ_sizes_get: (count, bytes) => s.sizes(s.env, count, bytes),
            proc_exit: code => { throw new Exit(code); },
            sched_yield: () => OK,
            random_get: (at, count) => {
                for (let i = 0; i < count; i += 65536)
                    crypto.getRandomValues(s.bytes(at + i, Math.min(65536, count - i)));
                return OK;
            },
            clock_res_get: (id, at) => { s.view.setBigUint64(at, 1000000n, true); return OK; },
            clock_time_get: (id, precision, at) => {
                s.view.setBigUint64(at, BigInt(Math.round((id === 0 ? Date.now() : performance.now()) * 1e6)), true);
                return OK;
            },
            // only the clock is waited for: the module has one thread, and nothing else can happen meanwhile
            poll_oneoff: (from, to, count, got) => {
                const v = s.view;
                let end = Infinity;
                for (let i = 0; i < count; i++) if (v.getUint8(from + i * 48 + 8) === 0) {
                    const span = Number(v.getBigUint64(from + i * 48 + 24, true)) / 1e6;
                    const now = v.getUint32(from + i * 48 + 16, true) === 0 ? Date.now() : performance.now();
                    end = Math.min(end, performance.now() + (v.getUint16(from + i * 48 + 40, true) & 1 ? span - now : span));
                }
                if (end === Infinity) return NOSYS;
                const left = end - performance.now();
                if (left > 0 && typeof SharedArrayBuffer !== 'undefined') Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, left);
                while (performance.now() < end);
                s.bytes(to, 32).fill(0);
                s.bytes(to, 8).set(s.bytes(from, 8));
                v.setUint32(got, 1, true);
                return OK;
            },
            fd_close: f => s.open.delete(f) ? OK : BADF,
            fd_fdstat_get: (f, at) => {
                const h = held(f);
                if (!h) return BADF;
                s.bytes(at, 24).fill(0);
                s.view.setUint8(at, !h.node ? 2 : h.node.folder ? 3 : 4);
                s.view.setUint16(at + 2, h.append ? 1 : 0, true);
                // the three standard streams cannot be sought in: by that the libc knows a terminal, and hands over each line as it ends
                s.view.setBigUint64(at + 8, h.node ? 0x1fffffffn : 0x1fffffdbn, true);
                s.view.setBigUint64(at + 16, 0x1fffffffn, true);
                return OK;
            },
            fd_fdstat_set_flags: (f, flags) => {
                if (!held(f)) return BADF;
                held(f).append = Boolean(flags & 1);
                return OK;
            },
            fd_sync: f => held(f) ? OK : BADF,
            fd_datasync: f => held(f) ? OK : BADF,
            fd_tell: (f, to) => calls.fd_seek(f, 0n, 1, to),
            fd_pread: (...args) => position(calls.fd_read, ...args),
            fd_pwrite: (...args) => position(calls.fd_write, ...args),
            fd_filestat_set_size: (f, size) => {
                const node = held(f)?.node;
                if (!node) return BADF;
                if (node.folder) return ISDIR;
                if (size > 0xffffffffn || size < 0n) return FBIG;
                const n = Number(size);
                if (n > node.bytes.length) {
                    const buffer = new Uint8Array(n);
                    buffer.set(node.bytes.subarray(0, node.size));
                    node.bytes = buffer;
                } else if (n > node.size) node.bytes.fill(0, node.size, n);
                node.size = n;
                return OK;
            },
            fd_filestat_get: (f, at) => held(f) ? s.stat(held(f).node || {}, at) : BADF,
            fd_prestat_get: (f, at) => {
                if (f !== 3) return BADF;
                s.view.setUint32(at, 0, true);
                s.view.setUint32(at + 4, 1, true);
                return OK;
            },
            fd_prestat_dir_name: (f, at) => { s.bytes(at, 1)[0] = 47; return OK; },
            fd_seek: (f, by, whence, to) => {
                const h = held(f);
                if (!h || !h.node || h.node.folder) return h ? 70 : BADF;
                const at = Number(by) + (whence === 0 ? 0 : whence === 1 ? h.at : h.node.size);
                if (!Number.isSafeInteger(at) || at < 0 || whence > 2) return INVAL;
                h.at = at;
                s.view.setBigUint64(to, BigInt(at), true);
                return OK;
            },
            fd_read: (f, parts, count, got) => {
                const h = held(f), v = s.view;
                if (!h || (h.node && h.node.folder)) return h ? ISDIR : BADF;
                const from = h.node ? h.node.bytes : h.input || new Uint8Array(0), end = h.node ? h.node.size : from.length;
                let all = 0;
                for (let i = 0; i < count; i++) {
                    const some = Math.max(0, Math.min(v.getUint32(parts + i * 8 + 4, true), end - h.at));
                    s.bytes(v.getUint32(parts + i * 8, true), some).set(from.subarray(h.at, h.at + some));
                    h.at += some;
                    all += some;
                }
                v.setUint32(got, all, true);
                return OK;
            },
            fd_write: (f, parts, count, got) => {
                const h = held(f), v = s.view;
                if (!h || f === 0) return BADF;
                if (h.node?.folder) return ISDIR;
                let all = 0;
                for (let i = 0; i < count; i++) {
                    const some = s.bytes(v.getUint32(parts + i * 8, true), v.getUint32(parts + i * 8 + 4, true));
                    all += some.length;
                    if (!h.node) { if (some.length) s.out(some.slice(), f); continue; }
                    const n = h.node;
                    if (h.append) h.at = n.size;
                    if (h.at + some.length > 0xffffffff) return FBIG;
                    if (!some.length) continue;
                    if (h.at + some.length > n.bytes.length) {
                        const more = new Uint8Array(Math.max(4096, 2 * n.bytes.length, h.at + some.length));
                        more.set(n.bytes.subarray(0, n.size));
                        n.bytes = more;
                    }
                    if (h.at > n.size) n.bytes.fill(0, n.size, h.at);
                    n.bytes.set(some, h.at);
                    h.at += some.length;
                    n.size = Math.max(n.size, h.at);
                }
                v.setUint32(got, all, true);
                return OK;
            },
            fd_readdir: (f, at, room, cookie, used) => {
                const h = held(f);
                if (!h || !h.node || !h.node.folder) return h ? NOTDIR : BADF;
                const under = h.path === '/' ? '/' : h.path + '/';
                const all = [['.', h.node], ['..', h.node]];
                for (const [path, node] of s.nodes) if (path.length > under.length && path.startsWith(under) && !path.includes('/', under.length)) all.push([path.slice(under.length), node]);
                let put = 0;
                for (let i = Number(cookie); i < all.length && put < room; i++) {
                    const name = text.encode(all[i][0]), one = new Uint8Array(24 + name.length), v = new DataView(one.buffer);
                    v.setBigUint64(0, BigInt(i + 1), true);
                    v.setBigUint64(8, BigInt(i + 1), true);
                    v.setUint32(16, name.length, true);
                    v.setUint8(20, all[i][1].folder ? 3 : 4);
                    one.set(name, 24);
                    const some = one.subarray(0, room - put);
                    s.bytes(at + put, some.length).set(some);
                    put += some.length;
                }
                s.view.setUint32(used, put, true);
                return OK;
            },
            path_open: (base, follow, at, count, how, rights, inherited, flags, to) => {
                const path = s.path(base, at, count);
                let node = s.at(path);
                if (node && (how & 5) === 5) return EXIST;
                if (!node) {
                    if (!(how & 1)) return NOENT;
                    const above = s.nodes.get(path.slice(0, path.lastIndexOf('/')) || '/');
                    if (!above || !above.folder) return NOENT;
                    node = { bytes: new Uint8Array(0), size: 0 };
                    s.nodes.set(path, node);
                }
                if ((how & 2) && !node.folder) return NOTDIR;
                if (node.link) return NOENT;
                if (how & 8) { if (node.folder) return ISDIR; node.size = 0; }
                let f = 4;
                while (s.open.has(f)) f++;
                s.open.set(f, { path, node, at: 0, append: (flags & 1) !== 0 });
                s.view.setUint32(to, f, true);
                return OK;
            },
            path_filestat_get: (base, follow, at, count, to) => { const n = s.at(s.path(base, at, count)); return n ? s.stat(n, to) : NOENT; },
            path_readlink: (base, at, count, to, room, used) => {
                const n = s.nodes.get(s.path(base, at, count));
                if (!n || !n.link) return n ? INVAL : NOENT;
                const some = n.link.subarray(0, room);
                s.bytes(to, some.length).set(some);
                s.view.setUint32(used, some.length, true);
                return OK;
            },
            path_create_directory: (base, at, count) => {
                const path = s.path(base, at, count);
                if (s.nodes.has(path)) return EXIST;
                if (!parent(path)?.folder) return parent(path) ? NOTDIR : NOENT;
                s.nodes.set(path, { folder: true });
                return OK;
            },
            path_unlink_file: (base, at, count) => {
                const path = s.path(base, at, count);
                if (s.nodes.get(path)?.folder) return ISDIR;
                return s.nodes.delete(path) ? OK : NOENT;
            },
            path_remove_directory: (base, at, count) => {
                const path = s.path(base, at, count), node = s.nodes.get(path);
                if (!node?.folder) return node ? NOTDIR : NOENT;
                if (path === '/') return BUSY;
                if (children(path).length) return NOTEMPTY;
                s.nodes.delete(path);
                return OK;
            },
            path_rename: (base, at, count, other, to, long) => {
                const from = s.path(base, at, count), dest = s.path(other, to, long);
                const node = s.nodes.get(from), prior = s.nodes.get(dest);
                if (!node) return NOENT;
                if (from === dest) return OK;
                if (from === '/' || dest === '/') return BUSY;
                if (dest.startsWith(from + '/')) return INVAL;
                if (!parent(dest)?.folder) return parent(dest) ? NOTDIR : NOENT;
                if (prior?.folder && !node.folder) return ISDIR;
                if (prior && !prior.folder && node.folder) return NOTDIR;
                if (prior?.folder && children(dest).length) return NOTEMPTY;
                for (const path of [from, ...(node.folder ? children(from) : [])]) {
                    s.nodes.set(dest + path.slice(from.length), s.nodes.get(path));
                    s.nodes.delete(path);
                }
                for (const h of s.open.values())
                    if (h.path === from || h.path?.startsWith(from + '/'))
                        h.path = dest + h.path.slice(from.length);
                return OK;
            },
        };
        return { wasi_snapshot_preview1: new Proxy(calls, { get: (all, name) => all[name] || (() => NOSYS) }) };
    }
}
