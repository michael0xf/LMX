// Use the exact hiredis RESP formatter and streaming parser shipped in the
// WASI module. Node owns the socket. No native addon or external Redis library.
import {createConnection} from 'node:net';
import {openLibraries} from '../libraries.mjs';

const LIMIT = 1 << 20;
let reactor;
export async function redis(args, host = '127.0.0.1', port = 6379) {
    if (!Number.isInteger(port) || port < 1 || port > 65535) throw RangeError('Invalid port');
    if (typeof host !== 'string' || !host || host.includes('\0') || Buffer.byteLength(host) > 253)
        throw Error('Invalid host');
    if (!Array.isArray(args) || !args.length || args.length > 256) throw Error('Invalid Redis arguments');
    let size = 0;
    const values = args.map(value => {
        if (typeof value !== 'string' || value.includes('\0')) throw TypeError('Expected UTF-8 text without NUL');
        size += Buffer.byteLength(value);
        if (size > LIMIT) throw RangeError('Redis command too long');
        return Buffer.from(value);
    });

    // Keep only the compiled runtime between requests. Reader state and
    // guest addresses belong to this call even when several overlap.
    const {exports:e} = await (reactor ??= openLibraries());
    const bytes = () => Buffer.from(e.memory.buffer);
    const read = p => bytes().readUInt32LE(p);
    const pointers = [];
    function alloc(length) {
        const p = e.malloc(length) >>> 0;
        if (!p) throw Error('WASM allocation failed');
        pointers.push(p);
        return p;
    }
    let remaining = LIMIT, entries = 10000;
    function decode(p, depth = 0) {
        if (!p || depth >= 64 || --entries < 0) throw Error('Large Redis reply');
        // hiredis.h redisReply in the pinned wasm32 ABI.
        switch (read(p)) {
        case 1:
        case 5: {
            const len = read(p + 24), ptr = read(p + 28);
            if ((remaining -= len) < 0) throw Error('Large Redis reply');
            return bytes().toString('utf8', ptr, ptr + len);
        }
        case 2: {
            const count = read(p + 36), items = read(p + 40);
            if (count > entries) throw Error('Large Redis array');
            return Array.from({length:count}, (_, i) => decode(read(items + 4 * i), depth + 1));
        }
        case 3: return String(bytes().readBigInt64LE(p + 8));
        case 4: return null;
        case 6: throw Error('Redis command failed');
        default: throw Error('Unsupported Redis reply');
        }
    }
    let socket, reader, command, reply;
    try {
        const argv = alloc(4 * values.length), out = alloc(4);
        for (const [i, value] of values.entries()) {
            const p = alloc(value.length + 1);
            bytes().set(value, p);
            bytes()[p + value.length] = 0;
            bytes().writeUInt32LE(p, argv + 4 * i);
        }
        const n = Number(e.redisFormatCommandArgv(out, values.length, argv, 0));
        if (n < 1) throw Error('Redis command formatting failed');
        command = read(out);
        const payload = Buffer.from(bytes().subarray(command, command + n));
        reader = e.redisReaderCreate();
        if (!reader) throw Error('Redis reader allocation failed');
        // read.h redisReader.maxelements, aligned int64 in wasm32.
        bytes().writeBigInt64LE(10000n, reader + 152);
        const chunk = alloc(65536);
        socket = createConnection({host, port, signal:AbortSignal.timeout(5000)});
        socket.write(payload);
        let total = 0;
        for await (const buffer of socket) {
            total += buffer.length;
            if (total > LIMIT + 256 * 1024) throw Error('Large Redis response');
            for (let i = 0; i < buffer.length; i += 65536) {
                const part = buffer.subarray(i, i + 65536);
                bytes().set(part, chunk);
                if (e.redisReaderFeed(reader, chunk, part.length) !== 0 || e.redisReaderGetReply(reader, out) !== 0)
                    throw Error('Invalid Redis response');
                reply = read(out);
                if (reply) return decode(reply);
            }
        }
        throw Error('Redis connection ended without a reply');
    } finally {
        socket?.destroy();
        if (reply) e.freeReplyObject(reply);
        if (reader) e.redisReaderFree(reader);
        if (command) e.redisFreeCommand(command);
        for (const p of pointers) e.free(p);
    }
}
