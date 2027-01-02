// Linux x86-64 host bindings. All native objects stay on this side of the ABI.
// The trusted Node application chooses which operations to offer to a guest.
import {isIP} from 'node:net';
import {pathToFileURL} from 'node:url';
import {realpathSync, statSync} from 'node:fs';

const LIMIT = 1 << 20;
function string(value, max = LIMIT) {
    if (typeof value !== 'string' || value.includes('\0') || Buffer.byteLength(value) > max)
        throw new TypeError('Expected bounded UTF-8 text without NUL');
    return value;
}
function acquire(value, label) {
    if (value == null) throw Error(label + ' failed');
    return value;
}
function success(rc, label) {
    if (rc !== 0) throw Error(label + ' returned ' + rc);
}
function portNo(n) {
    if (!Number.isInteger(n) || n < 1 || n > 65535) throw RangeError('Invalid port');
    return n;
}

export function network(koffi, lib) {
    const functions = new Map();
    function call(declaration, ...args) {
        if (!functions.has(declaration)) functions.set(declaration, lib.func(declaration));
        return functions.get(declaration)(...args);
    }
    function using(value, release, operation) {
        const handle = acquire(value, release.split('(')[0] + ' allocation');
        try { return operation(handle); }
        finally { call(release, handle); }
    }
    function parseIP(input) {
        const family = {4: 2, 6: 10}[isIP(string(input, 64))];
        if (!family) throw Error('Invalid IP address');
        const packed = Buffer.alloc(16), text = Buffer.alloc(64);
        if (call('int ares_inet_pton(int, str, void *)', family, input, packed) !== 1)
            throw Error('Invalid IP address');
        acquire(call('void *ares_inet_ntop(int, void *, void *, size_t)', family, packed, text, text.length), 'c-ares');
        return text.toString('utf8', 0, text.indexOf(0));
    }
    function endpoint(input) {
        const parts = /^(?:\[([0-9a-fA-F:]+)\]|([0-9.]+)):(\d{1,5})$/.exec(string(input, 45));
        if (!parts || isIP(parts[1] || parts[2]) !== (parts[1] ? 6 : 4)) throw Error('Expected IP:port');
        portNo(Number(parts[3]));
        // cn_endpoint_t starts with enum, uint16_t port and address union.
        const data = Buffer.alloc(24);
        success(call('int cn_endpoint_init(void *, str)', data, input), 'cute_net');
        const type = data.readInt32LE(0);
        if (type !== 1 && type !== 2) throw Error('Invalid endpoint');
        const ip = type === 1 ? [...data.subarray(6, 10)].join('.')
            : Array.from({length: 8}, (_, i) => data.readUInt16LE(i * 2 + 6).toString(16)).join(':');
        return {ip: parseIP(ip), port: data.readUInt16LE(4)};
    }

    // Libevent requires thread support before creating an event base.
    let threaded = false;
    function eventBackend() {
        if (!threaded) {
            success(call('int evthread_use_pthreads()'), 'libevent pthreads');
            threaded = true;
        }
        return using(call('void *event_base_new()'), 'void event_base_free(void *)', base => {
            success(call('int evthread_make_base_notifiable(void *)', base), 'event notification');
            return call('str event_base_get_method(void *)', base);
        });
    }
    function parseURI(uri) {
        return using(call('void *evhttp_uri_parse(str)', string(uri, 8192)), 'void evhttp_uri_free(void *)', p => ({
            scheme: call('str evhttp_uri_get_scheme(void *)', p),
            host: call('str evhttp_uri_get_host(void *)', p),
            port: call('int evhttp_uri_get_port(void *)', p),
            path: call('str evhttp_uri_get_path(void *)', p),
            query: call('str evhttp_uri_get_query(void *)', p)
        }));
    }
    function dyadLoopback() {
        // dyad_shutdown frees all streams. This adapter only owns its private stream.
        if (call('int dyad_getStreamCount()') !== 0) throw Error('Dyad in use');
        call('void dyad_init()');
        try {
            const server = acquire(call('void *dyad_newStream()'), 'dyad');
            success(call('int dyad_listenEx(void *, str, int, int)', server, '127.0.0.1', 0, 1), 'dyad listen');
            return call('str dyad_getAddress(void *)', server);
        } finally { call('void dyad_shutdown()'); }
    }
    const enetBuffer = koffi.struct({data: 'void *', dataLength: 'size_t'});
    const send = lib.func('enet_socket_send', 'int', ['int', 'void *', koffi.pointer(enetBuffer), 'size_t']);
    const receive = lib.func('enet_socket_receive', 'int', ['int', 'void *', koffi.pointer(enetBuffer), 'size_t']);
    function udpLoopback(message) {
        const data = Buffer.from(string(message, 4096));
        if (!data.length) throw Error('Empty datagram');
        success(call('int enet_initialize()'), 'ENet');
        const fd = call('int enet_socket_create(int)', 2);
        try {
            if (fd < 0) throw Error('ENet datagram socket failed');
            const addr = Buffer.alloc(8);
            success(call('int enet_address_set_host_ip(void *, str)', addr, '127.0.0.1'), 'ENet IP');
            success(call('int enet_socket_bind(int, void *)', fd, addr), 'ENet bind');
            success(call('int enet_socket_get_address(int, void *)', fd, addr), 'ENet local address');
            if (send(fd, addr, {data, dataLength: data.length}, 1) !== data.length) throw Error('ENet send failed');
            const mask = new Uint32Array([2]);
            success(call('int enet_socket_wait(int, void *, uint32_t)', fd, mask, 1500), 'ENet wait');
            if (!(mask[0] & 2)) throw Error('ENet timeout');
            const received = Buffer.alloc(data.length);
            const size = receive(fd, null, {data: received, dataLength: data.length}, 1);
            if (size < 0) throw Error('ENet receive failed');
            return received.toString('utf8', 0, size);
        } finally {
            if (fd >= 0) call('void enet_socket_destroy(int)', fd);
            call('void enet_deinitialize()');
        }
    }
    function curl(operation) {
        return using(call('void *curl_easy_init()'), 'void curl_easy_cleanup(void *)', operation);
    }
    function encodeURL(text) {
        const n = Buffer.byteLength(string(text));
        return curl(h => using(call('void *curl_easy_escape(void *, str, int)', h, text, n),
            'void curl_free(void *)', p => koffi.decode(p, 'char', -1)));
    }
    // Pass libcurl a bounded, memory-backed FILE. No JS callback survives the call.
    const libc = koffi.load(null);
    const memopen = libc.func('void *fmemopen(void *, size_t, str)');
    const flush = libc.func('int fflush(void *)'), tell = libc.func('long ftell(void *)');
    const closeFile = libc.func('int fclose(void *)');
    function curlGet(url, caFile) {
        const u = new URL(string(url, 8192));
        if (!['https:', 'http:'].includes(u.protocol) || u.username || u.password)
            throw Error('Expected an HTTP(S) URL without credentials');
        return curl(h => {
            const body = Buffer.alloc(LIMIT + 2);
            const stream = acquire(memopen(body, body.length, 'wb'), 'fmemopen');
            try {
                function option(id, type, value) {
                    success(call('int curl_easy_setopt(void *, int, ...)', h, id, type, value), 'curl option ' + id);
                }
                option(10002, 'str', u.href);            // URL
                option(45, 'long', 1);                  // FAILONERROR
                option(99, 'long', 1);                  // NOSIGNAL
                option(155, 'long', 10000);             // TIMEOUT_MS
                option(114, 'long', LIMIT);             // MAXFILESIZE
                option(10001, 'void *', stream);        // WRITEDATA
                option(10177, 'str', 'localhost,127.0.0.1,::1');
                if (caFile) option(10065, 'str', string(caFile, 4096));
                success(call('int curl_easy_perform(void *)', h), 'HTTP request');
                success(flush(stream), 'HTTP body');
                const total = tell(stream);
                if (total < 0 || total > LIMIT) throw Error('Invalid HTTP body length');
                return Buffer.from(body.subarray(0, total));
            } finally { closeFile(stream); }
        });
    }
    function kurlFile(filename) {
        // Limit kurl to a trusted host file URL. Remote HTTP(S) goes through
        // curlGet, which retains libcurl's certificate and hostname checks.
        const path = realpathSync(string(filename, 4096));
        const stat = statSync(path);
        if (!stat.isFile() || stat.size < 1 || stat.size > LIMIT) throw Error('Expected a nonempty file up to 1 MiB');
        return using(call('void *kurl_open(str, void *)', pathToFileURL(path).href, null), 'int kurl_close(void *)', h => {
            const data = Buffer.alloc(stat.size);
            const bytes = call('long kurl_read(void *, void *, size_t)', h, data, data.length);
            if (bytes !== data.length) throw Error('Short kurl read');
            return data;
        });
    }

    function sha256(text) {
        const data = Buffer.from(string(text)), out = Buffer.alloc(32), size = new Uint32Array(1);
        const digest = acquire(call('void *EVP_sha256()'), 'SHA-256');
        if (call('int EVP_Digest(void *, size_t, void *, void *, void *, void *)',
            data, data.length, out, size, digest, null) !== 1 || size[0] !== out.length)
            throw Error('OpenSSL digest failed');
        return out.toString('hex');
    }
    function hex(text) {
        const data = Buffer.from(string(text)), out = Buffer.alloc(data.length * 2 + 1);
        if (call('int sodium_init()') < 0) throw Error('libsodium startup failed');
        return call('str sodium_bin2hex(void *, size_t, void *, size_t)', out, out.length, data, data.length);
    }
    function base64(text) {
        const data = Buffer.from(string(text)), size = new BigUint64Array(1);
        const out = Buffer.alloc(Math.ceil(data.length / 3) * 4 + 1);
        success(call('int mbedtls_base64_encode(void *, size_t, void *, void *, size_t)',
            out, out.length, size, data, data.length), 'mbedTLS base64');
        return out.toString('ascii', 0, Number(size[0]));
    }
    function x509UTC(seconds) {
        if (!Number.isSafeInteger(seconds)) throw TypeError('Expected Unix seconds');
        const values = new Int32Array(6);
        success(call('int mbedtls_x509_time_gmtime(long, void *)', seconds, values), 'X.509 UTC');
        return [...values];
    }
    function p256PublicKey(bytes) {
        if (!Buffer.isBuffer(bytes) || bytes.length !== 64) throw TypeError('Expected 64 public key bytes');
        return call('int p256_validate_pubkey(void *)', bytes) === 0;
    }
    function x25519Peer(bytes) {
        if (!Buffer.isBuffer(bytes) || bytes.length !== 32) throw TypeError('Expected 32 public key bytes');
        // The bundled Everest TLS parser consumes a length-prefixed public key.
        const context = Buffer.alloc(64), peer = Buffer.concat([Buffer.from([32]), bytes]);
        success(call('int mbedtls_everest_setup(void *, int)', context, 9), 'Everest X25519');
        try {
            success(call('int mbedtls_everest_read_public(void *, void *, size_t)', context, peer, peer.length),
                'Everest peer key');
            return Buffer.from(context.subarray(32));
        } finally { call('void mbedtls_everest_free(void *)', context); }
    }
    function tlsCiphers() {
        const mbedtls = [];
        const list = acquire(call('void *mbedtls_ssl_list_ciphersuites()'), 'TLS suites');
        for (let i = 0; ; i++) {
            const id = koffi.decode(list, i * 4, 'int');
            if (!id) break;
            mbedtls.push(call('str mbedtls_ssl_get_ciphersuite_name(int)', id));
        }
        const method = acquire(call('void *TLS_client_method()'), 'TLS client');
        const openssl = using(call('void *SSL_CTX_new(void *)', method), 'void SSL_CTX_free(void *)', ctx =>
            using(call('void *SSL_new(void *)', ctx), 'void SSL_free(void *)', ssl => {
                const names = [];
                for (let i = 0; ; i++) {
                    const name = call('str SSL_get_cipher_list(void *, int)', ssl, i);
                    if (!name) return names;
                    names.push(name);
                }
            }));
        return {openssl, mbedtls};
    }

    let sshReady = false;
    function sshSession(body) {
        if (!sshReady) {
            success(call('int libssh2_init(int)', 0), 'libssh2');
            sshReady = true;
        }
        const session = call('void *libssh2_session_init_ex(void *, void *, void *, void *)', null, null, null, null);
        return using(session, 'int libssh2_session_free(void *)', body);
    }
    function sshAlgorithms(method = 0) {
        if (!Number.isInteger(method) || method < 0 || method > 7) throw RangeError('Invalid SSH method');
        return sshSession(session => {
            const names = [null];
            const count = call('int libssh2_session_supported_algs(void *, int, _Out_ void **)', session, method, names);
            if (count < 0) throw Error('Cannot read SSH algorithm list');
            try {
                return Array.from({length: count}, (_, i) => koffi.decode(names[0], i * 8, 'str'));
            } finally { if (names[0]) call('void libssh2_free(void *, void *)', session, names[0]); }
        });
    }

    // Only the host can open a socket. Complete the transport handshake and
    // verify an independently supplied, pinned host key before returning metadata.
    // No SSH authentication is attempted and no handle crosses the boundary.
    function sshHandshake(ip, port, expected) {
        if (isIP(string(ip, 64)) !== 4 || !/^SHA256:[A-Za-z0-9+/]{43}$/.test(string(expected, 64)))
            throw Error('Expected IPv4 address and OpenSSH SHA256 fingerprint');
        const address = Buffer.alloc(16);
        address.writeUInt16LE(2);
        address.writeUInt16BE(portNo(port), 2);
        if (call('int ares_inet_pton(int, str, void *)', 2, ip, address.subarray(4)) !== 1)
            throw Error('Invalid SSH address');
        const fd = libc.func('int socket(int, int, int)')(2, 1 | 0x80000, 0); // SOCK_STREAM | SOCK_CLOEXEC
        if (fd < 0) throw Error('Could not create SSH socket');
        try {
            const set = libc.func('int setsockopt(int, int, int, void *, uint32_t)');
            const timeout = new BigInt64Array([5n, 0n]);
            for (const key of [20, 21]) success(set(fd, 1, key, timeout, timeout.byteLength), 'SSH socket timeout');
            success(libc.func('int connect(int, void *, uint32_t)')(fd, address, address.length), 'SSH connect');
            return sshSession(session => {
                call('void libssh2_session_set_timeout(void *, long)', session, 5000);
                success(call('int libssh2_session_handshake(void *, int)', session, fd), 'SSH handshake');
                const hash = acquire(call('void *libssh2_hostkey_hash(void *, int)', session, 3), 'SSH host fingerprint');
                const key = Buffer.from(koffi.decode(hash, 'uint8_t', 32)).toString('base64').replace(/=+$/, '');
                if ('SHA256:' + key !== expected) throw Error('SSH host key mismatch');
                const method = id => call('str libssh2_session_methods(void *, int)', session, id);
                const result = {keyExchange: method(0), hostKey: method(1), cipher: method(2)};
                call('int libssh2_session_disconnect_ex(void *, int, str, str)', session, 11, 'Done', '');
                return result;
            });
        } finally { libc.func('int close(int)')(fd); }
    }

    function bsonJSON(json) {
        const n = Buffer.byteLength(string(json));
        const document = call('void *bson_new_from_json(str, long, void *)', json, n, null);
        return using(document, 'void bson_destroy(void *)', doc =>
            using(call('void *bson_as_relaxed_extended_json(void *, void *)', doc, null),
                'void bson_free(void *)', p => koffi.decode(p, 'char', -1)));
    }
    function mongoDatabase(uri) {
        return using(call('void *mongoc_uri_new(str)', string(uri, 8192)), 'void mongoc_uri_destroy(void *)',
            p => call('str mongoc_uri_get_database(void *)', p));
    }
    const pgOption = koffi.struct({keyword: 'str', envvar: 'void *', compiled: 'void *', val: 'void *',
        label: 'void *', dispchar: 'void *', dispsize: 'int'});
    function postgresDatabase(info) {
        return using(call('void *PQconninfoParse(str, void *)', string(info, 8192), null),
            'void PQconninfoFree(void *)', options => {
                for (let i = 0; ; i++) {
                    const row = koffi.decode(options, i * koffi.sizeof(pgOption), pgOption);
                    if (!row.keyword) return null;
                    if (row.keyword === 'dbname') return row.val ? koffi.decode(row.val, 'char', -1) : null;
                }
            });
    }
    function mysqlPacket(sql) {
        const n = Buffer.byteLength(string(sql));
        // Linux LP64 trilogy_buffer_t and trilogy_builder_t use size_t and pointers.
        const buffer = Buffer.alloc(24), builder = Buffer.alloc(40);
        success(call('int trilogy_buffer_init(void *, size_t)', buffer, 128), 'Trilogy buffer');
        try {
            success(call('int trilogy_builder_init(void *, void *, uint8_t)', builder, buffer, 0), 'Trilogy builder');
            success(call('int trilogy_build_query_packet(void *, str, size_t)', builder, sql, n), 'MySQL packet');
            call('void trilogy_builder_finalize(void *)', builder);
            const len = koffi.decode(buffer, 'size_t'), ptr = koffi.decode(buffer, 16, 'void *');
            if (len !== n + 5) throw Error('Invalid MySQL packet length');
            return Buffer.from(koffi.decode(ptr, 'uint8_t', len));
        } finally { call('void trilogy_buffer_free(void *)', buffer); }
    }
    function commandArgs(args) {
        if (!Array.isArray(args) || !args.length || args.length > 256) throw Error('Invalid Redis arguments');
        let bytes = 0;
        for (const item of args) {
            bytes += Buffer.byteLength(string(item));
            if (bytes > LIMIT) throw RangeError('Redis command too long');
        }
        return [args.length, args, null];
    }
    function redisCommand(args) {
        const ptr = [null];
        const size = call('int64_t redisFormatCommandArgv(_Out_ void **, int, str *, void *)', ptr, ...commandArgs(args));
        if (size < 0) throw Error('Redis formatting failed');
        return using(ptr[0], 'void redisFreeCommand(void *)', p => Buffer.from(koffi.decode(p, 'uint8_t', size)));
    }

    const timeval = koffi.struct({seconds: 'long', micros: 'long'});
    const connectRedis = lib.func('redisConnectWithTimeout', 'void *', ['str', 'int', timeval]);
    const timeoutRedis = lib.func('redisSetTimeout', 'int', ['void *', timeval]);
    const replyType = koffi.struct({type: 'int', integer: 'int64_t', decimal: 'double', length: 'size_t',
        text: 'void *', ver: 'int', elements: 'size_t', items: 'void *'});
    function redis(args, host = '127.0.0.1', port = 6379) {
        const argv = commandArgs(args), timeout = {seconds: 5, micros: 0};
        let remaining = LIMIT, entries = 10000;
        function decode(p, depth = 0) {
            if (depth >= 64 || --entries < 0) throw Error('Large Redis reply');
            const r = koffi.decode(acquire(p, 'Redis reply'), replyType);
            switch (r.type) {
            case 1:
            case 5:
                remaining -= r.length;
                if (remaining < 0) throw Error('Large Redis reply');
                return koffi.decode(r.text, 'char', r.length);
            case 2:
                if (r.elements > entries) throw Error('Large Redis array');
                return Array.from({length: r.elements}, (_, i) =>
                    decode(koffi.decode(r.items, i * 8, 'void *'), depth + 1));
            case 3: return String(r.integer);
            case 4: return null;
            case 6: throw Error('Redis command failed');
            default: throw Error('Unsupported Redis response');
            }
        }
        return using(connectRedis(string(host, 253), portNo(port), timeout), 'void redisFree(void *)', h => {
            if (koffi.decode(h, koffi.sizeof('void *'), 'int') !== 0) throw Error('Redis connection failed');
            success(timeoutRedis(h, timeout), 'Redis timeout');
            const reply = call('void *redisCommandArgv(void *, int, str *, void *)', h, ...argv);
            return using(reply, 'void freeReplyObject(void *)', decode);
        });
    }
    // Trusted-host entry points only. No SQL or server addresses are taken
    // from a guest. Use appropriately restricted accounts on the server.
    function postgres(options, sql, limit, cell) {
        const db = call('void *PQconnectdb(str)', string(options.uri, 8192));
        return using(db, 'void PQfinish(void *)', h => {
            if (call('int PQstatus(void *)', h) !== 0) throw Error('PostgreSQL connection failed');
            const result = call('void *PQexecParams(void *, str, int, void *, void *, void *, void *, int)',
                h, sql, 0, null, null, null, null, 0);
            return using(result, 'void PQclear(void *)', r => {
                if (call('int PQresultStatus(void *)', r) !== 2) throw Error('Expected PostgreSQL query results');
                const n = call('int PQnfields(void *)', r);
                if (n < 0 || n > 512) throw Error('Invalid column count');
                const columns = Array.from({length: n}, (_, i) => call('str PQfname(void *, int)', r, i));
                const count = Math.min(limit, call('int PQntuples(void *)', r));
                const rows = Array.from({length: count}, (_, j) => columns.map((_, i) => {
                    if (call('int PQgetisnull(void *, int, int)', r, j, i)) return null;
                    return cell(call('void *PQgetvalue(void *, int, int)', r, j, i),
                        call('int PQgetlength(void *, int, int)', r, j, i));
                }));
                return {columns, rows};
            });
        });
    }
    function bson(text, body) {
        const doc = call('void *bson_new_from_json(str, long, void *)', text, Buffer.byteLength(text), null);
        return using(doc, 'void bson_destroy(void *)', body);
    }
    let mongoReady = false;
    function mongo(options, filter, limit, cell) {
        if (!mongoReady) {
            call('void mongoc_init()');
            mongoReady = true;
        }
        const {database, collection} = options;
        if (!string(database, 128) || !string(collection, 256)) throw Error('Expected database and collection');
        const client = call('void *mongoc_client_new(str)', string(options.uri, 8192));
        return using(client, 'void mongoc_client_destroy(void *)', h => {
            const c = call('void *mongoc_client_get_collection(void *, str, str)', h, database, collection);
            return using(c, 'void mongoc_collection_destroy(void *)', coll =>
                bson(filter, selector => bson(JSON.stringify({limit}), opts => {
                    const cursor = call('void *mongoc_collection_find_with_opts(void *, void *, void *, void *)',
                        coll, selector, opts, null);
                    return using(cursor, 'void mongoc_cursor_destroy(void *)', iter => {
                        const doc = [null], rows = [];
                        while (rows.length < limit && call('bool mongoc_cursor_next(void *, _Out_ void **)', iter, doc)) {
                            const len = [0];
                            const json = call('void *bson_as_canonical_extended_json(void *, _Out_ size_t *)', doc[0], len);
                            rows.push([using(json, 'void bson_free(void *)', p => cell(p, len[0]))]);
                        }
                        if (call('bool mongoc_cursor_error(void *, void *)', iter, null)) throw Error('MongoDB find failed');
                        return {columns: ['document'], rows};
                    });
                })));
        });
    }
    // Layouts from the pinned Trilogy C headers on Linux LP64.
    const socketOptions = koffi.struct({
        hostname: 'str', path: 'str', database: 'str', username: 'str', password: 'str',
        password_len: 'size_t', encoding: 'uint8_t', ssl_mode: 'int', tls_min: 'int', tls_max: 'int',
        port: 'uint16_t', ssl_ca: 'str', capath: 'str', cert: 'str', cipher: 'str', crl: 'str', crlpath: 'str',
        key: 'str', suites: 'str', connect: timeval, read: timeval, write: timeval,
        keepalive: 'bool', idle: 'uint16_t', count: 'uint16_t', interval: 'uint16_t', cleartext: 'bool',
        flags: 'int', maxPacket: 'size_t', privdata: 'void *'
    });
    if (koffi.sizeof(socketOptions) !== 216) throw Error('Unexpected Trilogy socket ABI');
    const connect = lib.func('trilogy_connect', 'int', ['void *', koffi.pointer(socketOptions)]);
    function mysql(options, sql, limit, cell) {
        const {host, port = 3306, database = '', user, password = '', ca = ''} = options;
        if (!ca && !['127.0.0.1', '::1'].includes(host)) throw Error('A MySQL CA file is required outside loopback');
        const timeout = {seconds: 10, micros: 0};
        const opts = {hostname: string(host, 253), database: string(database) || null, username: string(user),
            password: string(password), password_len: Buffer.byteLength(password), port: portNo(port),
            encoding: 45, ssl_mode: ca ? 1 : 0, ssl_ca: string(ca, 4096) || null,
            connect: timeout, read: timeout, write: timeout};
        const conn = Buffer.alloc(32984);
        success(call('int trilogy_init(void *)', conn), 'Trilogy startup');
        try {
            success(connect(conn, opts), 'MySQL connection');
            const count = [0];
            const rc = call('int trilogy_query(void *, str, size_t, _Out_ uint64_t *)',
                conn, sql, Buffer.byteLength(sql), count);
            if (rc !== -12 || count[0] < 1 || count[0] > 512) throw Error('Expected MySQL query results');
            const column = Buffer.alloc(128);
            const columns = Array.from({length: count[0]}, () => {
                success(call('int trilogy_read_full_column(void *, void *)', conn, column), 'MySQL column');
                return cell(koffi.decode(column, 64, 'void *'), koffi.decode(column, 72, 'size_t'));
            });
            const values = Buffer.alloc(24 * count[0]), rows = [];
            while (rows.length < limit) {
                const code = call('int trilogy_read_full_row(void *, void *)', conn, values);
                if (code === -2) break;
                success(code, 'MySQL row');
                rows.push(columns.map((_, i) => values[24 * i] ? null :
                    cell(koffi.decode(values, 24 * i + 8, 'void *'), koffi.decode(values, 24 * i + 16, 'size_t'))));
            }
            // Send COM_QUIT before freeing the socket, also for a bounded
            // result. With unread rows close may return a pending packet.
            const closed = call('int trilogy_close(void *)', conn);
            if (rows.length < limit) success(closed, 'MySQL close');
            return {columns, rows};
        } finally { call('void trilogy_free(void *)', conn); }
    }
    function database(kind, options, query, limit = 100) {
        if (!Number.isInteger(limit) || limit < 1 || limit > 10000) throw RangeError('Invalid row limit');
        if (!string(query)) throw Error('Empty query');
        let room = LIMIT;
        function cell(p, bytes) {
            if (!Number.isSafeInteger(bytes) || bytes < 0 || bytes > room) throw Error('Invalid database cell size');
            room -= bytes;
            return bytes ? koffi.decode(acquire(p, 'Read column'), 'char', bytes) : '';
        }
        switch (kind) {
        case 'postgresql': return postgres(options, query, limit, cell);
        case 'mysql': return mysql(options, query, limit, cell);
        case 'mongodb': return mongo(options, query, limit, cell);
        default: throw Error('Unknown database');
        }
    }

    return Object.freeze({parseIP, endpoint, eventBackend, parseURI, dyadLoopback, udpLoopback,
        encodeURL, curlGet, kurlFile, sha256, hex, base64, x509UTC, p256PublicKey, x25519Peer,
        tlsCiphers, sshAlgorithms, sshHandshake, bsonJSON, mongoDatabase, postgresDatabase, mysqlPacket,
        redisCommand, redis, database});
}
