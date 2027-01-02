import { strict as assert } from 'node:assert';
import { readFileSync } from 'node:fs';
import { WASI } from 'node:wasi';
import { createNetwork } from '../network.mjs';
import { posix } from '../../posix/index.mjs';

const wasi = new WASI({ version: 'preview1', returnOnExit: true });
const memory = () => instance.exports.memory;
const stage = process.argv[3];
const host = stage ? posix(memory, wasi.wasiImport, null, process.argv[1], process.argv[2]) : null;
const net = createNetwork(memory, { unix: host?.unix });
const { instance } = await WebAssembly.instantiate(readFileSync(process.argv[2]), {
  wasi_snapshot_preview1: host?.wasi_snapshot_preview1 ?? wasi.wasiImport, lmx_net: net.lmx_net
});
try {
  assert.equal(wasi.start(instance), 0);
  if (!host) assert.equal(net.lmx_net.socket(3, 0), -58); // no credentials provider
  // A closed HTTP loop must return all descriptors to the bounded TCP pool.
  for (let i = 0; i < 256; ++i) assert.equal(net.lmx_net.socket(1, 0), 4096 + i);
  assert.equal(net.lmx_net.socket(1, 0), -33);
  for (let i = 0; i < 256; ++i) assert.equal(net.lmx_net.close(4096 + i), 0);
  assert.equal(net.lmx_net.lookup(-1, 12, 0), -21);
  Buffer.from(instance.exports.memory.buffer, 32, 7).write('0.0.0.0');
  assert.equal(net.lmx_net.lookup(32, 7, 128), -2); // no wildcard listeners by default
} finally {
  await net.close();
  host?.close();
}
