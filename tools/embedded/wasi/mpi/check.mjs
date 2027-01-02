import assert from 'node:assert/strict';
import {pathToFileURL} from 'node:url';
import {vector} from './index.mjs';
export function checkMPI() {
  for (const values of [[-153, 42], [0, -2147483648, 2147483647], Array.from({length: 2049}, (_, i) => i - 1024)]) {
    const result = vector('pnetcdf', values);
    assert.deepEqual(result.values, values);
    assert.equal(result.bytes.subarray(0, 4).toString('hex'), '43444601');
    // Independent verification of the CDF-1 int32 payload, stored big-endian.
    const offset = result.bytes.length - values.length * 4;
    for (let i = 0; i < values.length; ++i) assert.equal(result.bytes.readInt32BE(offset + 4 * i), values[i]);
  }
  for (const bad of [[0], [1,NaN], [0,2147483648], new Array(2)]) assert.throws(() => vector('pnetcdf', bad));
  return ['libpnetcdf.a'];
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) console.log(checkMPI());
