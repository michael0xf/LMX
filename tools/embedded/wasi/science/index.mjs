// Each instance has its own WASI state, linear memory and optional preopens.
import {createHash} from 'node:crypto';
import {mkdtempSync, readFileSync, rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {WASI} from 'node:wasi';

let compiled;
export function openScience({preopens = {}} = {}) {
  if (!compiled) {
    const data = readFileSync(new URL('./science.wasm', import.meta.url));
    const info = JSON.parse(readFileSync(new URL('./science.json', import.meta.url), 'utf8'));
    if (createHash('sha256').update(data).digest('hex') !== info.sha256)
      throw Error('WASI science digest mismatch');
    compiled = new WebAssembly.Module(data);
  }
  const wasi = new WASI({version:'preview1', args:['/science.wasm'], env:{}, preopens, returnOnExit:true});
  const instance = new WebAssembly.Instance(compiled, wasi.getImportObject());
  wasi.initialize(instance);
  return instance;
}

const formats = new Map([
  ['hdf5', ['lmx_hdf5']],
  ['mat', ['lmx_mat', 0]],
  ['mat73', ['lmx_mat', 1]],
  ['netcdf', ['lmx_netcdf', 0]],
  ['netcdf4', ['lmx_netcdf', 1]],
  ['cdf5', ['lmx_netcdf', 2]]
]);

export function vector(format, values) {
  if (!formats.has(format)) throw Error('Unknown scientific format');
  if (!Array.isArray(values) || !values.length || values.length > 65536)
    throw TypeError('Expected an int32 array with 1 to 65536 items');
  for (const n of values) {
    if ((n | 0) !== n) throw TypeError('Expected an int32 array');
  }
  const [operation, ...options] = formats.get(format);
  const dir = mkdtempSync(join(tmpdir(), 'lmx-vector-'));
  try {
    const {exports:e} = openScience({preopens:{'/tmp':dir}});
    const ptr = e.malloc(values.length * 8) >>> 0;
    if (!ptr) throw Error('WASI allocation failed');
    try {
      const output = ptr + values.length * 4;
      new Int32Array(e.memory.buffer, ptr, values.length).set(values);
      const code = e[operation](ptr, values.length, output, ...options);
      if (code) throw Error(format + ' read/write failed: ' + code);
      return {bytes:readFileSync(join(dir,'vector')),
              values:[...new Int32Array(e.memory.buffer, output, values.length)]};
    } finally { e.free(ptr); }
  } finally { rmSync(dir, {recursive:true, force:true}); }
}
