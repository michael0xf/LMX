import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
import {openScience, vector} from './index.mjs';

export function checkScience() {
  const mod = new WebAssembly.Module(readFileSync(new URL('./science.wasm', import.meta.url)));
  assert(WebAssembly.Module.imports(mod).every(item => item.module === 'wasi_snapshot_preview1'));
  const {exports:e} = openScience();
  for (const name of ['H5Fcreate','H5LTread_dataset_int','Mat_VarRead','nc_create','nc_get_var_int'])
    assert.equal(typeof e[name], 'function', name);
  const values = [-2147483648, -123, 0, 42, 2147483647];
  const magic = {hdf5:'894844460d0a1a0a',mat:'4d41544c4142',mat73:'4d41544c4142',
                 netcdf:'43444601',netcdf4:'894844460d0a1a0a',cdf5:'43444605'};
  for (const [format, sig] of Object.entries(magic)) {
    const data = vector(format, values);
    assert.deepEqual(data.values, values, format);
    assert.equal(data.bytes.subarray(0, sig.length/2).toString('hex'), sig, format);
    if (format === 'mat73')
      assert.equal(data.bytes.subarray(512,520).toString('hex'), magic.hdf5);
  }
  assert.throws(() => vector('hdf5', [2147483648]), /int32/);
  assert.throws(() => vector('mat', new Array(1)), /int32/);
  assert.throws(() => vector('netcdf', []), /int32/);
  return ['libhdf5.a','libhdf5_hl.a','liblmx_matio.a','libnetcdf.a'];
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href)
  console.log('WASI scientific file checks passed:', checkScience().join(', '));
