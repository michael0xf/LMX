// Offline codecs and command construction. Each call has a fresh WASI heap.
import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';
import {WASI} from 'node:wasi';

let compiled;
export function openDB() {
  if (!compiled) {
    const bytes = readFileSync(new URL('./db.wasm', import.meta.url));
    const info = JSON.parse(readFileSync(new URL('./db.json', import.meta.url), 'utf8'));
    if (createHash('sha256').update(bytes).digest('hex') !== info.sha256)
      throw Error('WASI DB digest mismatch');
    compiled = new WebAssembly.Module(bytes);
  }
  const wasi = new WASI({version:'preview1', args:['/db.wasm'], env:{}, preopens:{}, returnOnExit:true});
  const instance = new WebAssembly.Instance(compiled, wasi.getImportObject());
  wasi.initialize(instance);
  return instance;
}

function heap() {
  const {exports:e} = openDB();
  const bytes = () => Buffer.from(e.memory.buffer);
  function store(value) {
    if (typeof value === 'string') {
      if (value.includes('\0')) throw TypeError('NUL in C string');
      value = Buffer.from(value);
    }
    if (!(value instanceof Uint8Array) || value.length > 16 * 1024 * 1024)
      throw TypeError('Expected text or bytes up to 16 MiB');
    const p = e.malloc(value.length + 1) >>> 0;
    if (!p) throw Error('WASI allocation failed');
    bytes().set(value,p);
    bytes()[p + value.length] = 0;
    return p;
  }
  function text(p) {
    const buf = bytes();
    return new TextDecoder('utf-8', {fatal:true}).decode(buf.subarray(p,buf.indexOf(0,p)));
  }
  return {e, store, bytes, text};
}

export function postgresOptions(info) {
  if (typeof info !== 'string') throw TypeError('Expected connection string');
  const {e,store,bytes,text} = heap();
  const ptr = e.PQconninfoParse(store(info),0);
  if (!ptr) throw Error('Invalid PostgreSQL connection string');
  const result = {};
  // libpq-fe.h PQconninfoOption contains six pointers and one int in wasm32.
  for (let p = ptr; bytes().readUInt32LE(p); p += 28) {
    const value = bytes().readUInt32LE(p+12);
    if (value) result[text(bytes().readUInt32LE(p))] = text(value);
  }
  e.PQconninfoFree(ptr);
  return result;
}

export function postgresDatabase(info) {
  return postgresOptions(info).dbname ?? null;
}

export function mongoDatabase(uri) {
  if (typeof uri !== 'string') throw TypeError('Expected MongoDB URI');
  const {e,store,text} = heap();
  const ptr = e.lmx_mongo_database(store(uri));
  if (!ptr) throw Error('Invalid MongoDB database path or scheme');
  const db = text(ptr);
  e.bson_free(ptr);
  return db || null;
}

export function escapeBytea(data) {
  if (!(data instanceof Uint8Array)) throw TypeError('Expected bytes');
  const {e,store,text} = heap();
  const ptr = e.PQescapeBytea(store(data),data.length,store(Buffer.alloc(4)));
  if (!ptr) throw Error('Bytea encoding failed');
  const result = text(ptr);
  e.PQfreemem(ptr);
  return result;
}

export function unescapeBytea(str) {
  if (typeof str !== 'string') throw TypeError('Expected bytea text');
  const {e,store,bytes} = heap();
  const size = store(Buffer.alloc(4));
  const ptr = e.PQunescapeBytea(store(str),size);
  if (!ptr) throw Error('Bytea decoding failed');
  const result = Buffer.from(bytes().subarray(ptr, ptr + bytes().readUInt32LE(size)));
  e.PQfreemem(ptr);
  return result;
}

function command(collection, data, prepare) {
  if (typeof collection !== 'string' || !collection || !data || typeof data !== 'object' || Array.isArray(data))
    throw TypeError('Expected collection name and document');
  const ctx = heap();
  const {e,store,bytes,text} = ctx;
  const input = e.bson_new_from_json(store(JSON.stringify(data)), -1, 0);
  if (!input) throw TypeError('Invalid BSON input');
  const doc = prepare(ctx,store(collection),input);
  e.bson_destroy(input);
  if (!doc) throw Error('Invalid MongoDB command or concern');
  const ptr = e.bson_get_data(doc);
  const bson = Buffer.from(bytes().subarray(ptr,ptr + bytes().readUInt32LE(ptr)));
  const json = e.bson_as_relaxed_extended_json(doc,0);
  if (!json) throw Error('BSON conversion failed');
  const result = {bytes:bson, command:JSON.parse(text(json))};
  e.bson_free(json);
  e.bson_destroy(doc);
  return result;
}

export function findCommand(collection, filter, level = 'local') {
  if (!['local','majority','linearizable','available','snapshot'].includes(level))
    throw TypeError('Invalid read concern');
  return command(collection,filter,({e,store},name,input) => e.lmx_find(name,input,store(level)));
}

export function insertCommand(collection, document, {w='majority', journal, timeout=0} = {}) {
  function valid(n) { return Number.isInteger(n) && n >= 0 && n <= 2147483647; }
  if ((w !== 'majority' && !valid(w)) || !valid(timeout) ||
      (journal !== undefined && typeof journal !== 'boolean')) throw TypeError('Invalid write concern');
  return command(collection,document,({e},name,input) => e.lmx_insert(
    name,input,w === 'majority' ? -3 : w,journal === undefined ? -1 : Number(journal),timeout));
}
