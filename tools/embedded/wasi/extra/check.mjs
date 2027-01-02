// All calls use the same reactor. No native shared libraries, sockets or DNS.
import assert from 'node:assert/strict';

export async function checkExtra(libs) {
    const e = libs.exports;
    const checked = [], pointers = [];
    const alloc = size => {
        const p = e.malloc(size) >>> 0;
        assert.ok(p);
        pointers.push(p);
        data(p, size).fill(0);
        return p;
    };
    const data = (p, n) => Buffer.from(e.memory.buffer, p, n);
    const input = value => {
        const b = Buffer.from(value);
        const p = alloc(b.length + 1);
        data(p, b.length).set(b);
        return p;
    };
    const read = p => data(p, 4).readUInt32LE();
    const put = (p, n) => data(p, 4).writeUInt32LE(n);
    const string = p => {
        assert.ok(p);
        const b = Buffer.from(e.memory.buffer);
        const end = b.indexOf(0, p);
        assert.ok(end >= p);
        return b.toString('utf8', p, end);
    };
    try {
        const path = input('/home/тест/lmx.ini');
        assert.equal(string(e.gb_path_base_name(path)), 'lmx.ini');
        assert.equal(string(e.gb_path_extension(path)), 'ini');
        checked.push('liblmx_bundle_gb.a');

        const msg = input('яz');
        assert.equal(e.ic_next_char(msg, 0), 2);
        assert.equal(e.ic_prev_char(msg, 2), 0);
        checked.push('liblmx_isocline.a');

        const sizes = alloc(16);
        e.sshape_box_sizes(sizes, 1, 16);
        assert.deepEqual([read(sizes), read(sizes+4), read(sizes+8), read(sizes+12)], [24, 384, 36, 72]);
        e.stm_setup();
        const start = e.stm_now();
        assert.ok(e.stm_now() >= start);
        checked.push('liblmx_graphics_sokol.a');

        const argv = alloc(8), out = alloc(4);
        put(argv, input('GET'));
        put(argv + 4, msg);
        const wire = Buffer.from('*2\r\n$3\r\nGET\r\n$3\r\nяz\r\n');
        assert.equal(e.redisFormatCommandArgv(out, 2, argv, 0), BigInt(wire.length));
        assert.deepEqual(data(read(out), wire.length), wire);
        e.redisFreeCommand(read(out));
        const reader = e.redisReaderCreate();
        assert.ok(reader);
        assert.equal(e.redisReaderFeed(reader, input('$3\r\n'), 4), 0);
        assert.equal(e.redisReaderGetReply(reader, out), 0);
        assert.equal(read(out), 0);
        assert.equal(e.redisReaderFeed(reader, input('яz\r\n'), 5), 0);
        assert.equal(e.redisReaderGetReply(reader, out), 0);
        const reply = read(out);
        assert.equal(read(reply + 24), 3);
        assert.equal(string(read(reply + 28)), 'яz');
        e.freeReplyObject(reply);
        e.redisReaderFree(reader);
        checked.push('liblmx_db_hiredis.a');

        const escaped = e.curl_easy_escape(0, input('a? я'), 0);
        assert.equal(string(escaped), 'a%3F%20%D1%8F');
        const plain = e.curl_easy_unescape(0, escaped, 0, out);
        assert.equal(read(out), 5);
        assert.equal(string(plain), 'a? я');
        e.curl_free(plain);
        e.curl_free(escaped);
        const url = e.curl_url();
        assert.ok(url);
        assert.equal(e.curl_url_set(url, 0, input('https://lmx.test:8080/a/../b?q=42'), 0), 0);
        for (const [part, value] of [[5, 'lmx.test'], [6, '8080'], [7, '/b'], [8, 'q=42']]) {
            assert.equal(e.curl_url_get(url, part, out, 0), 0);
            assert.equal(string(read(out)), value);
            e.curl_free(read(out));
        }
        e.curl_url_cleanup(url);
        // The separate transport check accounts for libcurl.

        const buf = alloc(12), builder = alloc(64);
        assert.equal(e.trilogy_buffer_init(buf, 8), 0);
        assert.equal(e.trilogy_builder_init(builder, buf, 0), 0);
        assert.equal(e.trilogy_build_query_packet(builder, input('SELECT 42'), 9), 0);
        e.trilogy_builder_finalize(builder);
        assert.equal(read(buf), 14);
        assert.deepEqual(data(read(buf+8), 14), Buffer.from('\x0a\0\0\0\x03SELECT 42'));
        e.trilogy_buffer_free(buf);
        checked.push('liblmx_db_trilogy.a');

        // Issue a real c-ares query. Supply a deterministic A response to
        // the outgoing datagram, echoing its random ID and question.
        const loop = input('127.0.0.1');
        assert.equal(e.ares_library_init(0), 0);
        assert.equal(e.ares_init(out), 0);
        const channel = read(out), answer = alloc(8), packet = alloc(2048);
        assert.equal(e.ares_set_servers_csv(channel, loop), 0);
        assert.equal(e.lmx_ares_query(channel, input('lmx.test'), 1, answer), 0);
        let fd = 1;
        while (fd <= 16 && e.lmx_ares_pull(fd, packet, 2048) < 0) ++fd;
        assert.ok(fd <= 16);
        const response = data(packet, 42);
        assert.equal(response[12], 3);
        response.set([0x81, 0x80, 0,1, 0,1, 0,0, 0,0], 2);
        response.set([0xc0, 12, 0,1, 0,1, 0,0,0,60, 0,4, 127,0,0,1], 26);
        assert.equal(e.lmx_ares_push(fd, packet, 42), 42);
        e.ares_process_fd(channel, fd, -1);
        assert.equal(read(answer), 0);
        const record = read(answer + 4);
        assert.ok(record);
        assert.equal(e.ares_dns_record_rr_cnt(record, 1), 1);
        e.ares_dns_record_destroy(record);
        e.ares_destroy(channel);
        e.ares_library_cleanup();
        checked.push('libcares.a');

        // Send UDP between two different library implementations over lwIP.
        const enet = e.enet_socket_create(2), addr = alloc(8), iov = alloc(8);
        assert.ok(enet > 0);
        data(addr, 4).set([127,0,0,1]);
        data(addr+4, 2).writeUInt16LE(39500);
        assert.equal(e.enet_socket_bind(enet, addr), 0);
        const cute = alloc(64), dest = alloc(32), from = alloc(32);
        assert.equal(e.cn_socket_init2(cute, input('127.0.0.1:39501'), 8192, 8192), 0);
        assert.equal(e.cn_endpoint_init(dest, input('127.0.0.1:39500')), 0);
        assert.equal(e.cn_socket_send_internal(cute, dest, msg, 3), 3);
        put(iov, packet);
        put(iov + 4, 64);
        assert.equal(e.enet_socket_receive(enet, addr, iov, 1), 3);
        assert.equal(data(packet, 3).toString(), 'яz');
        assert.equal(data(addr+4, 2).readUInt16LE(), 39501);
        put(iov, input('PONG'));
        put(iov + 4, 4);
        assert.equal(e.enet_socket_send(enet, addr, iov, 1), 4);
        assert.equal(e.cn_socket_receive(cute, from, packet, 64), 4);
        assert.equal(data(packet, 4).toString(), 'PONG');
        e.cn_socket_cleanup(cute);
        e.enet_socket_destroy(enet);
        const peer = alloc(64), v6 = input('[::1]:39503');
        assert.equal(e.cn_socket_init2(cute, input('[::1]:39502'), 8192, 8192), 0);
        assert.equal(e.cn_socket_init2(peer, v6, 8192, 8192), 0);
        assert.equal(e.cn_endpoint_init(dest, v6), 0);
        assert.equal(e.cn_socket_send_internal(cute, dest, msg, 3), 3);
        assert.equal(e.cn_socket_receive(peer, from, packet, 64), 3);
        assert.equal(data(packet, 3).toString(), 'яz');
        e.cn_socket_cleanup(cute);
        e.cn_socket_cleanup(peer);
        checked.push('liblmx_sys_enet.a', 'liblmx_cute_net.a');

        // Typed dyad_Callback(void *event), forwarded from the guest's
        // function table. The accepted stream receives the exact UTF-8 bytes.
        const callback = new WebAssembly.Module(new Uint8Array([
            0,97,115,109,1,0,0,0, 1,5,1,96,1,127,0,
            2,7,1,1,104,1,102,0,0, 7,5,1,1,102,0,0
        ]));
        const table = e.__indirect_function_table;
        const index = table.grow(1);
        let received;
        const f = event => {
            if (read(event) === 2) e.dyad_addListener(read(event + 12), 7, index, 0);
            if (read(event) === 7) received = data(read(event + 20), read(event + 24)).toString();
        };
        table.set(index, new WebAssembly.Instance(callback, {h: {f}}).exports.f);
        e.dyad_init();
        try {
            const server = e.dyad_newStream(), client = e.dyad_newStream();
            e.dyad_addListener(server, 2, index, 0);
            assert.equal(e.dyad_listenEx(server, loop, 0, 1), 0);
            const port = e.dyad_getPort(server);
            assert.ok(port > 0);
            assert.equal(e.dyad_connect(client, loop, port), 0);
            for (let i = 0; i < 4; i++) e.dyad_update();
            assert.equal(e.dyad_getState(client), 3);
            assert.equal(e.dyad_getPort(client), port);
            e.dyad_write(client, msg, 3);
            for (let i = 0; i < 4; i++) e.dyad_update();
            assert.equal(e.dyad_getBytesSent(client), 3);
            assert.equal(received, 'яz');
        } finally {
            e.dyad_shutdown();
            table.set(index, null);
        }
        checked.push('liblmx_sys_dyad.a');

        return checked;
    } finally {
        for (const p of pointers) e.free(p);
    }
}
