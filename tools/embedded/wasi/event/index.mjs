import {WASI} from 'node:wasi';
import {readFileSync} from 'node:fs';
import {Worker} from 'node:worker_threads';
import {createHash} from 'node:crypto';

let code;
function open() {
  if (!code) {
    const bytes = readFileSync(new URL('event.wasm', import.meta.url));
    const doc = JSON.parse(readFileSync(new URL('event.json', import.meta.url), 'utf8'));
    if (createHash('sha256').update(bytes).digest('hex') !== doc.sha256)
      throw Error('Libevent WASM digest mismatch');
    code = new WebAssembly.Module(bytes);
  }
  const memory = new WebAssembly.Memory({initial: 128, maximum: 1024, shared: true});
  const wasi = new WASI({version: 'preview1', args: [], env: {}, preopens: {}, returnOnExit: true});
  const instance = new WebAssembly.Instance(code, {...wasi.getImportObject(), env: {memory}});
  wasi.initialize(instance);
  return instance.exports;
}

function allocate(api, n) {
  const p = api.malloc(Math.max(n, 1));
  if (!p) throw Error('Libevent allocation failed');
  return p;
}

function put(api, bytes) {
  const p = allocate(api, bytes.length);
  new Uint8Array(api.memory.buffer, p, bytes.length).set(bytes);
  return p;
}

function string(api, p) {
  if (!p) return null;
  const bytes = Buffer.from(api.memory.buffer, p);
  const end = bytes.indexOf(0);
  if (end < 0) throw Error('Unterminated URI field');
  return bytes.toString('utf8', 0, end);
}

// Components use libevent syntax. Percent escapes are kept, absent fields
// are null, and the integer port is -1 when it was omitted.
export function parseURI(text) {
  if (typeof text !== 'string' || text.includes('\0') || Buffer.byteLength(text) > 65536)
    throw TypeError('Expected a URI of at most 65536 bytes without NUL');
  const api = open();
  const source = put(api, Buffer.from(text + '\0'));
  const uri = api.evhttp_uri_parse(source);
  api.free(source);
  if (api.last_warning()) throw Error('Libevent allocation failed: errno ' + api.last_warning());
  if (!uri) throw new URIError('Invalid libevent URI');
  try {
    const result = {port: api.evhttp_uri_get_port(uri)};
    for (const key of ['scheme', 'userinfo', 'host', 'path', 'query', 'fragment'])
      result[key] = string(api, api['evhttp_uri_get_' + key](uri));
    return result;
  } finally {
    api.evhttp_uri_free(uri);
  }
}

function drain(api, buffer) {
  const size = api.evbuffer_get_length(buffer);
  const p = allocate(api, size);
  try {
    if (api.evbuffer_remove(buffer, p, size) !== size || api.evbuffer_get_length(buffer))
      throw Error('Evbuffer drain failed');
    return Buffer.from(new Uint8Array(api.memory.buffer, p, size));
  } finally {
    api.free(p);
  }
}

export function concatenate(chunks) {
  if (!Array.isArray(chunks) || chunks.length > 65536)
    throw TypeError('Expected up to 65536 byte arrays');
  let total = 0;
  for (const chunk of chunks) {
    if (!(chunk instanceof Uint8Array)) throw TypeError('Expected Uint8Array');
    if ((total += chunk.length) > 4194304) throw RangeError('Evbuffer exceeds 4 MiB');
  }
  const api = open();
  const buffer = api.evbuffer_new();
  if (!buffer) throw Error('Evbuffer allocation failed');
  try {
    for (const chunk of chunks) {
      const p = put(api, chunk);
      const rc = api.evbuffer_add(buffer, p, chunk.length);
      api.free(p);
      if (rc) throw Error('Evbuffer append failed');
    }
    return drain(api, buffer);
  } finally {
    api.evbuffer_free(buffer);
  }
}

function encode(lines) {
  if (!Array.isArray(lines) || lines.length > 65536)
    throw TypeError('Expected up to 65536 lines per producer');
  let total = 0;
  for (const line of lines) {
    if (typeof line !== 'string' || line.includes('\n') || !line.isWellFormed())
      throw TypeError('Expected a single well-formed line');
    if ((total += Buffer.byteLength(line) + 1) > 2097152) throw RangeError('Producer exceeds 2 MiB');
  }
  return Buffer.from(lines.length ? lines.join('\n') + '\n' : '');
}

// One evbuffer and two producers. Preserve the order within each input;
// ordering between the two producers is intentionally unspecified.
export async function mergeLines(left, right) {
  const inputs = [encode(left), encode(right)];
  const api = open();
  const workers = [];
  let timer;
  try {
    return await new Promise((resolve, reject) => {
      let ready = 0, blocked = 0, done = 0, lock, buffer, pointers;
      timer = setTimeout(() => reject(Error('Libevent worker timeout')), 30000);
      function receive(msg) {
        try {
          if (msg === 'ready' && ++ready === 2) {
            // All WASM data segments have been initialized. Allocate before
            // handing out the shared buffer, then require both trylocks to fail.
            buffer = api.evbuffer_new();
            lock = api.lock_new();
            pointers = inputs.map(data => put(api, data));
            if (!buffer || !lock || api.lock_enter(lock)) throw Error('Cannot lock evbuffer');
            workers.forEach((worker, i) => worker.postMessage({
              lock, buffer, data: pointers[i], length: inputs[i].length
            }));
          } else if (msg === 'blocked' && ++blocked === 2) {
            if (api.lock_leave(lock)) throw Error('Cannot release evbuffer');
          } else if (msg === 'done' && ++done === 2) {
            const bytes = drain(api, buffer);
            api.evbuffer_free(buffer);
            api.lock_free(lock);
            for (const p of pointers) api.free(p);
            const lines = bytes.toString('utf8').split('\n');
            if (lines.pop() !== '' || lines.length !== left.length + right.length)
              throw Error('Libevent line count mismatch');
            resolve(lines);
          }
        } catch (err) { reject(err); }
      }
      for (const lane of [0, 1]) {
        const worker = new Worker(new URL('worker.mjs', import.meta.url), {
          execArgv: [], workerData: {lane, code, memory: api.memory}
        });
        workers.push(worker);
        worker.on('message', receive);
        worker.once('error', reject);
        worker.once('exit', rc => { if (rc) reject(Error('Libevent worker failed: ' + rc)); });
      }
    });
  } finally {
    clearTimeout(timer);
    await Promise.all(workers.map(worker => worker.terminate()));
  }
}

export {open as openEvent};
