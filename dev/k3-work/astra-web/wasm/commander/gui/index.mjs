// WASI calls are synchronous. Keep the desktop event loop in its own worker,
// including selection requests from other applications while Commander waits.
import {MessageChannel, Worker, receiveMessageOnPort} from 'node:worker_threads';

function desktop(sound = false) {
    const {port1, port2} = new MessageChannel();
    const signal = new Int32Array(new SharedArrayBuffer(4));
    const worker = new Worker(new URL('./display.mjs', import.meta.url), {
        workerData: {port: port2, signal, sound}, transferList: [port2], execArgv: []
    });
    worker.unref();
    port1.unref();
    const events = [];
    function read(until) {
        for (;;) {
            const n = Atomics.load(signal, 0);
            const item = receiveMessageOnPort(port1);
            if (item) {
                if (item.message.error) throw Error(item.message.error);
                return item.message;
            }
            const left = until - Date.now();
            if (left <= 0) return null;
            Atomics.wait(signal, 0, n, left);
        }
    }
    function call(method, ...args) {
        const transfer = (method === 'present' || method === 'play') ? [args[0].buffer] : [];
        port1.postMessage({method, args}, transfer);
        const until = Date.now() + 10000;
        for (;;) {
            const item = read(until);
            if (!item) throw Error('Display timeout during ' + method);
            if (!item.event) return item.result;
            // Keep clicks and key ordering. Coalesce adjacent resize messages.
            if (item.event[0] === 7 && events.at(-1)?.[0] === 7) events.pop();
            events.push(item.event);
        }
    }
    return {
        call,
        pendingEscape() {
            // SQLite calls this while the guest cannot pump SDL. Preserve
            // the entire input order for the next ordinary event dispatch.
            for (let i = 0; i < 64; ++i) {
                const item = read(0);
                if (!item) break;
                events.push(item.event);
            }
            return events.some(e => e[0] === 1 && e[1] === 0xff1b);
        },
        poll(ms) {
            if (events.length) return events.shift();
            return read(ms < 0 ? Infinity : Date.now() + ms)?.event;
        },
        close() {
            try { call('close'); }
            finally { port1.close(); worker.terminate(); }
        }
    };
}

// Supply a synchronous display adapter for embedding and repeatable GUI tests.
// No synthetic display is opened if the actual desktop is unavailable.
export function createGUI(memory, connect = desktop, playback = () => desktop(true)) {
    const streams = new Map();
    let nextId = 1;
    function end(id) {
        const stream = streams.get(id);
        streams.delete(id);
        stream?.sink.close();
    }
    let display, clipboard;
    const bytes = (p, n) => new Uint8Array(memory().buffer, p >>> 0, n);
    const ints = (p, n) => new Int32Array(memory().buffer, p >>> 0, n);
    function string(p) {
        const b = bytes(p);
        return new TextDecoder().decode(b.subarray(0, b.indexOf(0)));
    }
    return {
        pendingEscape() { return display?.pendingEscape?.() ?? false; },
        pcm_open(rate, channels, capacity) {
            const sink = playback();
            try {
                if (sink.call('start', rate, channels, capacity)) {
                    const id = nextId++;
                    streams.set(id, {sink, channels, capacity});
                    return id;
                }
            } catch (error) { console.error('Commander audio:', error.message); }
            sink.close();
            return 0;
        },
        pcm_pending(id) { return streams.get(id)?.sink.call('pending') ?? -1; },
        pcm_push(id, p, frames) {
            const stream = streams.get(id);
            if (!stream || frames <= 0 || frames > stream.capacity) return 0;
            const data = bytes(p, frames * stream.channels * 4).slice();
            return Number(stream.sink.call('play', data));
        },
        pcm_close: end,
        screen(p) {
            try {
                display ??= connect();
                const {width, height, scale} = display.call('screen');
                ints(p, 3).set([width, height, Math.round(1000 * scale)]);
                return 1;
            } catch (error) {
                console.error('Commander display:', error.message);
                return 0;
            }
        },
        open(title, w, h) { return Number(display.call('open', string(title), w, h)); },
        resize(w, h) { display.call('resize', w, h); },
        cursor(id) { display?.call('cursor', id); },
        capture(enabled) { return Number(display.call('capture', Boolean(enabled))); },
        present(p, w, h, pitch) {
            const source = bytes(p, h * pitch);
            const copy = new Uint8Array(w * h * 4);
            if (pitch === w * 4) copy.set(source);
            else for (let y = 0; y < h; y++)
                copy.set(source.subarray(y * pitch, y * pitch + w * 4), y * w * 4);
            return Number(display.call('present', copy, w, h));
        },
        poll(p, ms) {
            const event = display.poll(ms);
            if (!event) return 0;
            const data = ints(p, 6);
            data.fill(0);
            data.set(event.slice(1));
            return event[0];
        },
        copy(png, p, n) { return Number(display.call('copy', Boolean(png), bytes(p, n).slice())); },
        paste(p, n) {
            if (!p) {
                const text = display.call('paste');
                clipboard = text == null ? null : new TextEncoder().encode(text);
                return clipboard?.length ?? -1;
            }
            if (n !== clipboard?.length) return -1;
            bytes(p, n).set(clipboard);
            clipboard = null;
            return n;
        },
        close() {
            for (const id of streams.keys()) end(id);
            try { display?.close(); }
            finally { display = clipboard = null; }
        }
    };
}
