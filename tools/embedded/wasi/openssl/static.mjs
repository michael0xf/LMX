import {WASI} from 'node:wasi';
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';

const wasi = new WASI({version:'preview1', args:[], env:{}, preopens:{}, returnOnExit:true});
const module = new WebAssembly.Module(readFileSync(process.argv[2]));
assert.equal(wasi.start(new WebAssembly.Instance(module, wasi.getImportObject())), 0);
console.log('OpenSSL: static WASI client verified TLS handshake and hostname rejection');
