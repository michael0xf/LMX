// End-to-end calls through the released guest. Never borrow a host library.
import assert from 'node:assert/strict';
import {rootCertificates} from 'node:tls';

export async function checkPorts(libs) {
    const e = libs.exports;
    const checked = [];
    const pointers = [];
    const alloc = n => {
        const p = e.malloc(n) >>> 0;
        assert.ok(p);
        pointers.push(p);
        return p;
    };
    const bytes = (p, n) => Buffer.from(e.memory.buffer, p, n);
    const input = data => {
        const b = Buffer.from(data);
        const p = alloc(b.length + 1);
        bytes(p, b.length + 1).fill(0).set(b);
        return p;
    };
    const read = p => bytes(p, 4).readUInt32LE();
    const put = (p, n) => bytes(p, 4).writeUInt32LE(n);
    const string = p => {
        assert.ok(p);
        const b = Buffer.from(e.memory.buffer);
        const end = b.indexOf(0, p);
        assert.ok(end >= p);
        return b.toString('utf8', p, end);
    };
    try {
        assert.ok(Math.abs(e.lmx_cephes_ndtr(0) - 0.5) < 1e-12);
        assert.ok(Math.abs(e.lmx_cephes_gamma(6) - 120) < 1e-10);
        checked.push('liblmx_cephes.a');

        const ctx = alloc(4096), slice = alloc(8), value = alloc(8);
        for (const v of [42.25, -3.5, 2 ** 40, 2 ** 63]) {
            const cbor = Buffer.alloc(9);
            cbor[0] = 0xfb;
            cbor.writeDoubleBE(v, 1);
            put(slice, input(cbor));
            put(slice + 4, cbor.length);
            e.QCBORDecode_Init(ctx, slice, 0);
            e.QCBORDecode_GetInt64ConvertAll(ctx, 2, value);
            const error = e.QCBORDecode_Finish(ctx);
            if (v === 2 ** 63) assert.notEqual(error, 0);
            else {
                assert.equal(error, 0);
                assert.equal(bytes(value, 8).readBigInt64LE(), BigInt(v < 0 ? -4 : Math.trunc(v)));
            }
        }
        checked.push('liblmx_storage_qcbor.a');

        const pdfOut = alloc(12), pdfBytes = alloc(65536);
        put(pdfOut, pdfBytes);
        put(pdfOut + 4, 65536);
        const pdf = e.lmx_pdf_open(pdfOut);
        assert.ok(pdf);
        const page = e.pdfioFileCreatePage(pdf, 0);
        assert.ok(page);
        assert.ok(e.pdfioStreamPuts(page, input('0 0 12 12 re f\n')));
        assert.ok(e.pdfioStreamClose(page));
        assert.ok(e.pdfioFileClose(pdf));
        const output = bytes(pdfBytes, read(pdfOut + 8));
        assert.ok(output.subarray(0, 5).equals(Buffer.from('%PDF-')));
        assert.ok(output.includes('%%EOF'));
        checked.push('liblmx_pdfio.a');

        const xml = Buffer.from('<d><n>А &amp; B</n></d>');
        const doc = e.xmlReadMemory(input(xml), xml.length, 0, 0, 0);
        assert.ok(doc);
        const content = e.xmlNodeGetContent(e.xmlDocGetRootElement(doc));
        assert.equal(string(content), 'А & B');
        e.free(content); // libxml2 defaults to the WASI allocator.
        e.xmlFreeDoc(doc);
        checked.push('libxml2.a');

        const parser = e.llhttp_alloc(1);
        assert.ok(parser);
        const stats = alloc(e.lmx_http_stats_size());
        e.lmx_http_stats(parser, stats);
        for (const part of ['POST /a', 'bc HTTP/1.1\r\nContent-Length: 3\r\n\r\na', 'bc'])
            assert.equal(e.llhttp_execute(parser, input(part), part.length), 0);
        assert.equal(e.llhttp_finish(parser), 0);
        assert.equal(read(stats + 4), 4);
        assert.equal(read(stats + 36), 3);
        assert.equal(read(stats + 40), 1);
        e.llhttp_free(parser);
        checked.push('liblmx_llhttp.a');

        const imageSize = 8 * 1024 * 1024, image = alloc(imageSize);
        const f = alloc(e.lmx_fat_file_size()), path = input('0:/Пример.txt'), n = alloc(4);
        const payload = Buffer.from('LMX WASI\n'), result = alloc(payload.length);
        for (const format of [1, 2]) {
            bytes(image, imageSize).fill(0);
            assert.equal(e.lmx_fat_attach(image, imageSize, format), 0);
            assert.equal(e.f_open(f, path, 0x0a), 0);
            assert.equal(e.f_write(f, input(payload), payload.length, n), 0);
            assert.equal(read(n), payload.length);
            assert.equal(e.f_close(f), 0);
            assert.equal(e.lmx_fat_detach(), 0);
            assert.equal(e.lmx_fat_attach(image, imageSize, 0), 0);
            assert.equal(e.f_open(f, path, 1), 0);
            assert.equal(e.f_read(f, result, payload.length, n), 0);
            assert.equal(read(n), payload.length);
            assert.deepEqual(bytes(result, payload.length), payload);
            assert.equal(e.f_close(f), 0);
            assert.equal(e.lmx_fat_detach(), 0);
        }
        checked.push('liblmx_storage_fatfs.a');

        const spreadsheet = alloc(8), title = input('Results');
        const writer = e.lmx_xlsx_open(spreadsheet, title);
        assert.ok(writer);
        e.xlsxiowrite_add_cell_string(writer, input('Ядро'));
        e.xlsxiowrite_add_cell_int(writer, 42n);
        e.xlsxiowrite_next_row(writer);
        assert.equal(e.xlsxiowrite_close(writer), 0);
        const data = read(spreadsheet), size = read(spreadsheet + 4);
        assert.ok(size > 1000);
        assert.ok(bytes(data, 4).equals(Buffer.from('PK\x03\x04')));
        const reader = e.xlsxioread_open_memory(data, BigInt(size), 1);
        assert.ok(reader);
        const sheet = e.xlsxioread_sheet_open(reader, title, 0);
        assert.ok(sheet);
        assert.equal(e.xlsxioread_sheet_next_row(sheet), 1);
        for (const expected of ['Ядро', '42']) {
            const cell = e.xlsxioread_sheet_next_cell(sheet);
            assert.equal(string(cell), expected);
            e.xlsxioread_free(cell);
        }
        e.xlsxioread_sheet_close(sheet);
        e.xlsxioread_close(reader);
        checked.push('liblmx_xlsxio_write.a');

        assert.ok(e.sodium_init() >= 0);
        assert.equal(string(e.sodium_bin2hex(alloc(7), 7, input('LMX'), 3)), '4c4d58');
        checked.push('libsodium.a');

        for (const getPath of [e.wai_getModulePath, e.wai_getExecutablePath]) {
            const length = getPath(0, 0, 0), dir = alloc(4);
            assert.ok(length > 0);
            const name = alloc(length);
            assert.equal(getPath(name, length, dir), length);
            assert.equal(bytes(name, length).subarray(read(dir) + 1).toString(), 'libraries.wasm');
        }
        checked.push('liblmx_extras_whereami.a');

        const samples = new Int16Array([-32768, 0, 16384]);
        const floats = alloc(12);
        e.ma_pcm_convert(floats, 5, input(new Uint8Array(samples.buffer)), 2, 3n, 0);
        assert.ok(Math.abs(bytes(floats, 12).readFloatLE(0) + 1) < 0.001);
        assert.equal(bytes(floats, 12).readFloatLE(4), 0);
        assert.ok(Math.abs(bytes(floats, 12).readFloatLE(8) - 0.5) < 0.001);
        checked.push('liblmx_media_miniaudio.a');

        const record = e.bson_new_from_json(input('{"lang":"LMX","value":42}'), -1, 0);
        assert.ok(record);
        const json = e.bson_as_relaxed_extended_json(record, 0);
        assert.deepEqual(JSON.parse(string(json)), {lang: 'LMX', value: 42});
        e.bson_free(json);
        e.bson_destroy(record);
        const oid = alloc(12);
        e.bson_oid_init(oid, 0);
        const firstId = Buffer.from(bytes(oid, 12));
        e.bson_oid_init(oid, 0);
        assert.notDeepEqual(bytes(oid, 12), firstId);
        checked.push('libbson2.a');

        // Non-blocking transports run wholly in guest memory. No network
        // connection, remote server or host credentials are involved.
        const stream = alloc(28), send = alloc(8192);
        bytes(stream, 28).fill(0);
        put(stream + 12, send);
        put(stream + 16, 8192);
        assert.equal(e.libssh2_init(0), 0);
        const session = e.lmx_ssh_open(stream);
        assert.ok(session);
        assert.equal(e.libssh2_session_handshake(session, 0x7fffffff), -37); // EAGAIN
        assert.match(bytes(send, read(stream + 20)).toString(), /^SSH-2\.0-/);
        assert.equal(e.libssh2_session_free(session), 0);
        e.libssh2_exit();
        checked.push('libssh2.a');

        // Initialize the standard Mbed TLS providers. Only ephemeral data
        // is used. Certificate parsing reads a public Node root certificate.
        assert.equal(e.psa_crypto_init(), 0);
        const entropy = alloc(32), count = alloc(4);
        assert.equal(e.mbedtls_hardware_poll(0, entropy, 32, count), 0);
        assert.equal(read(count), 32);
        checked.push('libmbedcrypto.a');
        const group = e.mbedtls_ecp_curve_info_from_name(input('x25519'));
        assert.ok(group);
        assert.equal(e.mbedtls_everest_setup(ctx, read(group)), 0);
        e.mbedtls_everest_free(ctx);
        checked.push('libeverest.a');
        const secret = alloc(32), pub = alloc(64);
        try {
            assert.equal(e.p256_gen_keypair(secret, pub), 0);
            assert.equal(e.p256_validate_pubkey(pub), 0);
        } finally { e.sodium_memzero(secret, 32); }
        checked.push('libp256m.a');
        const crt = alloc(8192);
        const pem = Buffer.from(rootCertificates[0]);
        e.mbedtls_x509_crt_init(crt);
        assert.equal(e.mbedtls_x509_crt_parse(crt, input(pem), pem.length + 1), 0);
        e.mbedtls_x509_crt_free(crt);
        checked.push('libmbedx509.a');
        const config = alloc(8192), ssl = alloc(8192);
        e.mbedtls_ssl_config_init(config);
        e.mbedtls_ssl_init(ssl);
        assert.equal(e.mbedtls_ssl_config_defaults(config, 0, 0, 0), 0);
        e.lmx_tls_random(config);
        assert.equal(e.mbedtls_ssl_setup(ssl, config), 0);
        put(stream + 20, 0);
        e.lmx_tls_stream(ssl, stream);
        assert.equal(e.mbedtls_ssl_handshake(ssl), -0x6900); // WANT_READ
        assert.ok(read(stream + 20) > 5);
        assert.equal(bytes(send, 5)[0], 22); // TLS handshake record
        e.mbedtls_ssl_free(ssl);
        e.mbedtls_ssl_config_free(config);
        checked.push('libmbedtls.a');
    } finally {
        for (const ptr of pointers) e.free(ptr);
    }
    return checked.sort();
}
