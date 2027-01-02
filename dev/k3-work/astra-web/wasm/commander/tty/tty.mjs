// Controller on the Node main thread, synchronous WASI calls in the guest
// worker. NcConsole alone decodes UTF-8, escape sequences, mouse and paste.
import {isMainThread} from 'node:worker_threads';

const READ = 0, WRITE = 1, EVENT = 2, EOF = 3, SIZE = 4, RAW = 5;
const REQUEST = 6, ACK = 7, MODE = 8, HEADER = 9;
const CAPACITY = 65536;
const signals = ['SIGINT', 'SIGHUP', 'SIGTERM'];
const reset = '\x1b[?2004l\x1b[?1006l\x1b[?1002l\x1b[?1000l\x1b[m\x1b[?25h\x1b[?7h\x1b[?1049l';

function notify(words, field) {
    Atomics.add(words, field, 1);
    Atomics.notify(words, field);
}

// Pass state in workerData. Always call close() on worker exit, even on a
// trap, so the terminal can be restored independently of C exit callbacks.
export function openTerminal() {
    const input = process.stdin, output = process.stdout;
    if (!isMainThread || !input.isTTY || !output.isTTY)
        throw new Error('Commander requires a terminal for stdin and stdout');
    const state = new SharedArrayBuffer(4 * HEADER + CAPACITY);
    const words = new Int32Array(state, 0, HEADER);
    const bytes = new Uint8Array(state, 4 * HEADER);
    const original = input.isRaw;
    words[RAW] = Number(original);
    let closed = false, listening = false, full = false;

    function resize() {
        const [columns, rows] = output.getWindowSize();
        Atomics.store(words, SIZE, (rows << 16) | columns);
        notify(words, EVENT);
    }
    function stop() {
        Atomics.store(words, EOF, 1);
        notify(words, EVENT);
    }

    // Keep backpressure on the stream even when a paste is larger than
    // the shared buffer. Only one side writes each absolute byte counter.
    function pump() {
        if (closed || full) return;
        while (input.readableLength) {
            const read = Atomics.load(words, READ), write = Atomics.load(words, WRITE);
            const free = CAPACITY - ((write - read) >>> 0);
            if (!free) {
                const wait = Atomics.waitAsync(words, READ, read);
                if (!wait.async) continue;
                full = true;
                wait.value.then(() => { full = false; pump(); });
                return;
            }
            const at = write & (CAPACITY - 1);
            const chunk = input.read(Math.min(free, CAPACITY - at, input.readableLength));
            if (!chunk) return;
            bytes.set(chunk, at);
            Atomics.store(words, WRITE, write + chunk.length);
            notify(words, EVENT);
        }
    }

    // Acknowledge only after the host has changed mode. This also avoids
    // racing the first raw key with the switch away from canonical input.
    async function serve() {
        while (!closed) {
            const last = Atomics.load(words, ACK);
            const wait = Atomics.waitAsync(words, REQUEST, last);
            if (wait.async) await wait.value;
            if (closed) return;
            const requested = Atomics.load(words, REQUEST);
            const mode = Atomics.load(words, MODE);
            try {
                input.setRawMode(Boolean(mode));
                if (!listening) {
                    input.on('readable', pump);
                    listening = true;
                }
                Atomics.store(words, RAW, Number(input.isRaw));
            } catch {
                Atomics.store(words, RAW, -1);
                stop();
            }
            Atomics.store(words, ACK, requested);
            Atomics.notify(words, ACK);
        }
    }

    function close() {
        if (closed) return;
        closed = true;
        stop();
        Atomics.notify(words, REQUEST);
        Atomics.notify(words, READ);
        input.off('readable', pump);
        input.off('end', stop);
        input.off('error', stop);
        clearInterval(measure);
        output.off('resize', resize);
        for (const sig of signals) process.off(sig, stop);
        process.off('exit', close);
        if (listening) { input.pause(); input.unref(); }
        if (input.isRaw !== original) {
            // Normally nc_restore already did both. Also recover on a trap.
            try { input.setRawMode(original); }
            finally { if (process.env.TERM !== 'dumb') output.write(reset); }
        }
    }
    resize();
    output.on('resize', resize);
    // A slave PTY inherited after setsid need not be a controlling terminal.
    // No SIGWINCH is delivered in that case. Node 24 caches rows and columns
    // until its TTY handle is asked to measure the screen again.
    const measure = setInterval(() => output._refreshSize?.(), 80);
    measure.unref();
    input.on('end', stop);
    input.on('error', stop);
    for (const sig of signals) process.on(sig, stop);
    process.once('exit', close);
    serve();
    return {state, close};
}

// memory is a getter because WebAssembly.instantiate resolves imports before
// the module exports its memory. Delegate ordinary files and output to WASI.
export function terminalImports(state, memory, wasi) {
    if (isMainThread) throw new Error('Run the WASI terminal in a worker');
    const words = new Int32Array(state, 0, HEADER);
    const bytes = new Uint8Array(state, 4 * HEADER);
    const load = field => Atomics.load(words, field);
    const available = () => (load(WRITE) - load(READ)) >>> 0;
    let geometry = load(SIZE);
    // Do not consume the key. The normal Commander input loop will
    // distinguish Esc from an escape sequence and dispose of the page.
    let escapeAt = null;
    function pendingEscape() {
        if (available() !== 1 || bytes[load(READ) & (CAPACITY - 1)] !== 27) {
            escapeAt = null;
            return false;
        }
        const now = performance.now();
        escapeAt ??= now;
        return now - escapeAt >= 20;
    }

    function poll(timeout) {
        const end = timeout < 0 ? Infinity : performance.now() + timeout;
        for (;;) {
            const tick = load(EVENT);
            if (available()) return 1;
            if (load(EOF)) return -1;
            if (load(SIZE) !== geometry) return 0;
            const left = end - performance.now();
            if (left <= 0) return 0;
            Atomics.wait(words, EVENT, tick, left);
        }
    }
    function raw(mode) {
        if (mode < 0) return load(RAW);
        const last = load(ACK);
        Atomics.store(words, MODE, mode);
        notify(words, REQUEST);
        while (load(ACK) === last) {
            if (Atomics.wait(words, ACK, last, 5000) === 'timed-out') return -1;
        }
        return load(RAW);
    }
    function fd_read(fd, iov, count, result) {
        if (fd !== 0) return wasi.fd_read(fd, iov, count, result);
        const view = new DataView(memory().buffer);
        let n = 0;
        for (let i=0; i<count; ++i) {
            const p = view.getUint32(iov + i * 8, true);
            const length = view.getUint32(iov + i * 8 + 4, true);
            if (!length) continue;
            if (!n) {
                while (!available() && !load(EOF)) {
                    const tick = load(EVENT);
                    if (!available() && !load(EOF)) Atomics.wait(words, EVENT, tick);
                }
            }
            const read = load(READ), at = read & (CAPACITY - 1);
            const size = Math.min(length, available(), CAPACITY - at);
            if (!size) break;
            new Uint8Array(view.buffer, p, size).set(bytes.subarray(at, at + size));
            escapeAt = null;
            Atomics.store(words, READ, read + size);
            Atomics.notify(words, READ);
            n += size;
            if (size < length) break;
        }
        view.setUint32(result, n, true);
        return 0;
    }
    return {
        lmx_tty: {raw, poll, pendingEscape, size: () => (geometry = load(SIZE))},
        wasi_snapshot_preview1: {...wasi, fd_read}
    };
}
