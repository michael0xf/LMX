import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';
import {WASI} from 'node:wasi';

let compiled;
export function openOpenSSL() {
  if (!compiled) {
    const data = readFileSync(new URL('openssl.wasm',import.meta.url));
    const info = JSON.parse(readFileSync(new URL('openssl.json',import.meta.url),'utf8'));
    if (createHash('sha256').update(data).digest('hex') !== info.sha256)
      throw Error('WASI OpenSSL digest mismatch');
    compiled = new WebAssembly.Module(data);
  }
  const wasi = new WASI({version:'preview1',args:[],env:{},preopens:{},returnOnExit:true});
  const instance = new WebAssembly.Instance(compiled,wasi.getImportObject());
  wasi.initialize(instance);
  return instance;
}

export function sha256(bytes, instance = openOpenSSL()) {
  if (!(bytes instanceof Uint8Array) || bytes.length > 16777216) throw RangeError('Expected up to 16 MiB');
  const e = instance.exports;
  const p = e.malloc(bytes.length + 32) >>> 0;
  if (!p) throw Error('OpenSSL memory exhausted');
  try {
    new Uint8Array(e.memory.buffer,p,bytes.length).set(bytes);
    if (!e.SHA256(p,bytes.length,p + bytes.length)) throw Error('WASM SHA256 failed');
    return Buffer.from(new Uint8Array(e.memory.buffer,p + bytes.length,32));
  } finally { e.free(p); }
}
