// One isolated WASI instance per caller or worker. Host directory access is opt-in.
import { readFile } from 'node:fs/promises';
import { WASI } from 'node:wasi';
import { createHash } from 'node:crypto';
import { fileURLToPath, pathToFileURL } from 'node:url';

const encoder = new TextEncoder();
const decoder = new TextDecoder();
const limit = 0x7fffffff;

export async function openLibraries({preopens = {}} = {}) {
  const wasi = new WASI({version: 'preview1', args: [fileURLToPath(new URL('./libraries.wasm', import.meta.url))], env: {}, preopens, returnOnExit: true});
  const file = new URL('./libraries.wasm', import.meta.url);
  const code = await readFile(file);
  const info = JSON.parse(await readFile(new URL('./reactor.json', file), 'utf8'));
  if (createHash('sha256').update(code).digest('hex') !== info.sha256) throw new Error('WASI library digest mismatch');
  const {instance} = await WebAssembly.instantiate(code, wasi.getImportObject());
  wasi.initialize(instance);
  const e = instance.exports;
  // A call to a C library can grow memory. Always reacquire the current buffer.
  function read32(p) {
    return new DataView(e.memory.buffer).getUint32(p, true);
  }
  function string(p) {
    if (!p) throw new Error('NULL string');
    const bytes = new Uint8Array(e.memory.buffer);
    const start = p >>> 0;
    const end = bytes.indexOf(0, start);
    if (end < 0) throw new Error('Unterminated string');
    return decoder.decode(bytes.subarray(start, end));
  }
  function temporary(size, fn) {
    if (!Number.isSafeInteger(size) || size < 0 || size > limit) throw new RangeError('Invalid WASM buffer size');
    const ptr = e.malloc(size || 1) >>> 0;
    if (!ptr) throw new Error('WASM allocation failed');
    try {
      return fn(ptr);
    } finally {
      e.free(ptr);
    }
  }
  function input(bytes, fn) {
    if (!(bytes instanceof Uint8Array)) throw new TypeError('Expected a Uint8Array');
    if (bytes.buffer === e.memory.buffer) bytes = new Uint8Array(bytes);
    return temporary(bytes.length, p => {
      new Uint8Array(e.memory.buffer, p, bytes.length).set(bytes);
      return fn(p, bytes.length);
    });
  }
  function text(value, fn) {
    if (typeof value !== 'string' || value.includes('\0')) throw new TypeError('Expected a string without NUL');
    return input(encoder.encode(value + '\0'), (ptr, len) => fn(ptr, len - 1));
  }
  function transform(bytes, decompress, length) {
    return input(bytes, (src, n) => {
      const capacity = decompress ? length : e.compressBound(n) >>> 0;
      return temporary(capacity, dest => temporary(4, out => {
        new DataView(e.memory.buffer).setUint32(out, capacity, true);
        const code = (decompress ? e.uncompress : e.compress)(dest, out, src, n);
        if (code !== 0) throw new Error('zlib: ' + string(e.zError(code)));
        const size = read32(out);
        if (size > capacity || (decompress && size !== capacity)) throw new Error('Unexpected uncompressed length');
        return new Uint8Array(e.memory.buffer, dest, size).slice();
      }));
    });
  }
  // A fresh in-memory database for one statement. Return cells as UTF-8
  // text so a SQLite int64 never gets rounded to a JavaScript double.
  function sql(statement, maxRows = 100) {
    if (!Number.isInteger(maxRows) || maxRows < 1 || maxRows > 1000) throw new RangeError('Expected 1 to 1000 rows');
    if (typeof statement !== 'string' || Buffer.byteLength(statement) > 65536) throw new RangeError('Expected at most 64 KiB of SQL');
    return temporary(8, out => {
      const status = text(':memory:', name => e.sqlite3_open(name, out));
      const db = read32(out);
      if (!db) throw new Error('Cannot open SQLite in memory');
      const sqlError = () => new Error('SQLite: ' + string(e.sqlite3_errmsg(db)));
      try {
        if (status !== 0) throw sqlError();
        e.lmx_query_limits(db);
        return text(statement, (query, n) => {
          if (e.sqlite3_prepare_v2(db, query, n, out, out + 4) !== 0) throw sqlError();
          const stmt = read32(out);
          if (!stmt) throw new Error('Empty SQL statement');
          try {
            if (string(read32(out + 4)).trim()) throw new Error('Expected one SQL statement');
            if (!e.sqlite3_stmt_readonly(stmt)) throw new Error('Expected a read-only SQL statement');
            const width = e.sqlite3_column_count(stmt);
            const columns = Array.from({length: width}, (_, index) => string(e.sqlite3_column_name(stmt, index)));
            const rows = [];
            let budget = 1 << 20;
            while (true) {
              const result = e.sqlite3_step(stmt);
              if (result === 101) return {columns, rows, truncated: false}; // SQLITE_DONE
              if (result !== 100) throw sqlError(); // SQLITE_ROW
              if (rows.length === maxRows) return {columns, rows, truncated: true};
              const row = [];
              for (let index = 0; index < width; index++) {
                const type = e.sqlite3_column_type(stmt, index);
                if (type === 5) { row.push(null); continue; }
                const blob = type === 4;
                const value = (blob ? e.sqlite3_column_blob : e.sqlite3_column_text)(stmt, index) >>> 0;
                const size = e.sqlite3_column_bytes(stmt, index);
                budget -= blob ? 2 * size + 3 : size;
                if (budget < 0) throw new Error('SQLite result exceeds 1 MiB');
                const bytes = new Uint8Array(e.memory.buffer, value, size);
                row.push(blob ? "X'" + Buffer.from(bytes).toString('hex') + "'" : decoder.decode(bytes));
              }
              rows.push(row);
            }
          } finally {
            e.sqlite3_finalize(stmt);
          }
        });
      } finally {
        e.sqlite3_close(db);
      }
    });
  }
  function validXML(xml) {
    return text(xml, (p, n) => {
      const parser = e.XML_ParserCreate(0);
      if (!parser) throw new Error('Cannot allocate Expat parser');
      try { return e.XML_Parse(parser, p, n, 1) === 1; }
      finally { e.XML_ParserFree(parser); }
    });
  }
  return Object.freeze({
    exports: e,
    functions: Object.values(e).filter(value => typeof value === 'function').length,
    sqliteVersion: () => string(e.sqlite3_libversion()),
    zlibVersion: () => string(e.zlibVersion()),
    crc32: bytes => input(bytes, (p, n) => e.crc32(0, p, n) >>> 0),
    compress: bytes => transform(bytes, false),
    decompress: (bytes, length) => transform(bytes, true, length),
    sql, validXML, info
  });
}

async function main(args) {
  const libs = await openLibraries();
  if (args.length === 2 && args[0] === '--sql') {
    console.log(JSON.stringify(libs.sql(args[1])));
  } else if (args.length === 1 && args[0] === '--info') {
    const providers = await readFile(new URL('./providers.json',import.meta.url),'utf8').then(JSON.parse)
      .catch(error=>{ if(error.code!=='ENOENT') throw error; });
    const coverage = providers && {wasm:providers.wasm.length, static:providers.archives.length,
      dynamic:providers.wasm.length, modules:Object.keys(providers.modules).length,
      total:providers.archives.length};
    console.log(JSON.stringify({
      coverage, sqlite: libs.sqliteVersion(), zlib: libs.zlibVersion(),
      functions: libs.functions, mainModule: {linked: Object.keys(libs.info.linked).length,
      partial: libs.info.partial, unlinked: libs.info.unlinked}
    }, null, 2));
  } else {
    throw new Error('Use --info or --sql "SELECT ..."');
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  main(process.argv.slice(2)).catch(error => {
    console.error(error.message);
    process.exitCode = 1;
  });
}
