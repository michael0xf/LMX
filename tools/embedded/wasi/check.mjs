// Run against the exact libraries staged for the ZIP, including the Node entry point.
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { spawnSync } from 'node:child_process';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { deflateSync, inflateSync } from 'node:zlib';

const root = resolve(process.argv[2]);
const path = resolve(root, 'libraries.mjs');
const {openLibraries} = await import(pathToFileURL(path));
const raw = await readFile(resolve(root, 'libraries.wasm'));
const mod = await WebAssembly.compile(raw);
assert(WebAssembly.Module.imports(mod).every(item => item.module === 'wasi_snapshot_preview1'));
const manifest = JSON.parse(await readFile(resolve(root, 'contents.json'), 'utf8'));
const libs = await openLibraries();
const e = libs.exports;
if (manifest.files.includes('link.json')) {
  const pairs=JSON.parse(await readFile(resolve(root,'link.json'),'utf8'));
  assert.deepEqual(Object.keys(pairs).sort(),manifest.present);
  assert.equal(manifest.present.length,198);
  assert.deepEqual(manifest.missing,[]);
} else {
  assert.deepEqual([...Object.keys(libs.info.linked), ...Object.keys(libs.info.unlinked)].sort(), manifest.present);
}
assert(Object.keys(libs.info.linked).length >= 151);
assert(libs.functions > 17000);
assert.deepEqual(libs.sql("SELECT 6*7 AS n, 'Снег' AS text, NULL AS absent, x'ff' AS data"), {
  columns: ['n', 'text', 'absent', 'data'], rows: [['42', 'Снег', null, "X'ff'"]], truncated: false
});
assert.deepEqual(libs.sql('SELECT 9223372036854775807').rows, [['9223372036854775807']]);
assert.deepEqual(libs.sql('SELECT 1 AS n UNION ALL SELECT 2', 1), {columns: ['n'], rows: [['1']], truncated: true});
assert.throws(() => libs.sql('SELECT broken FROM absent'), /SQLite/);
assert.throws(() => libs.sql('SELECT 1; SELECT 2'), /one SQL/);
assert.throws(() => libs.sql('CREATE TABLE tmp(x)'), /read-only/);
assert.throws(() => libs.sql('WITH RECURSIVE t(n) AS (SELECT 0 UNION ALL SELECT n+1 FROM t) SELECT sum(n) FROM t'),
              /interrupted/);
assert.equal(libs.sql('SELECT sqlite_version()').rows[0][0], libs.sqliteVersion());
assert.equal(libs.validXML('<root lang="ru">данные</root>'), true);
assert.equal(libs.validXML('<root>'), false);
assert.equal(libs.crc32(Buffer.from('123456789')), 0xcbf43926);
for (const bytes of [Buffer.alloc(0), Buffer.from('привет'), Buffer.from('WASI '.repeat(60000))]) {
  const packed = libs.compress(bytes);
  assert.deepEqual(inflateSync(packed), bytes);
  assert.deepEqual(Buffer.from(libs.decompress(deflateSync(bytes), bytes.length)), bytes);
  assert.throws(() => libs.decompress(packed, bytes.length + 1), /length/);
}
assert.throws(() => libs.decompress(Buffer.from('corrupt'), 12), /zlib/);
assert.equal(e.lwip_htons(0xabcd), 0xcdab);
const buf = e.malloc(16384) >>> 0;
assert(buf);
try {
  const read32 = p => new DataView(e.memory.buffer).getUint32(p, true);
  const place = bytes => new Uint8Array(e.memory.buffer, buf, bytes.length).set(bytes);
  // cJSON allocates its own parse tree and output string.
  place(Buffer.from('{ "result": 42 }\0'));
  const doc = e.cJSON_Parse(buf);
  assert(doc);
  const out = e.cJSON_PrintUnformatted(doc);
  assert(out);
  assert.equal(Buffer.from(e.memory.buffer, out, 13).toString(), '{"result":42}');
  e.cJSON_free(out);
  e.cJSON_Delete(doc);
  // Exercise a QR encoder, including a position marker in the upper left.
  place(Buffer.from('LMX\0'));
  const qr = buf + 8192;
  assert.equal(e.qrcodegen_encodeText(buf, buf + 1024, qr, 0, 1, 40, -1, 1), 1);
  assert.equal(e.qrcodegen_getSize(qr), 21);
  assert.equal(e.qrcodegen_getModule(qr, 0, 0), 1);
  // Encode and decode an actual two-pixel RGBA PNG.
  const rgba = Buffer.from([255, 0, 0, 255, 0, 0, 255, 80]);
  place(rgba);
  assert.equal(e.lodepng_encode32(buf + 8, buf + 12, buf, 2, 1), 0);
  const png = read32(buf + 8);
  assert.equal(e.lodepng_decode32(buf + 16, buf + 20, buf + 24, png, read32(buf + 12)), 0);
  const pixels = read32(buf + 16);
  assert.equal(read32(buf + 20), 2);
  assert.equal(read32(buf + 24), 1);
  assert.deepEqual(Buffer.from(e.memory.buffer, pixels, rgba.length), rgba);
  e.free(pixels);
  e.free(png);
} finally {
  e.free(buf);
}
const cli = (...args) => spawnSync(process.execPath, [path, ...args], {encoding: 'utf8', timeout: 15000});
assert.equal(JSON.parse(cli('--info').stdout).functions, libs.functions);
assert.deepEqual(JSON.parse(cli('--sql', 'SELECT 6*7').stdout).rows, [['42']]);
assert.equal(cli('--sql', 'SELECT bad FROM absent').status, 1);
console.log('WASI libraries:', libs.functions, 'functions, SQLite', libs.sqliteVersion(),
            'zlib', libs.zlibVersion(), 'CRC32, Expat, lwIP, cJSON, QR, PNG and CLI passed');
