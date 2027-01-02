import { strict as assert } from 'node:assert';
import { readFileSync } from 'node:fs';
import { WASI } from 'node:wasi';
import { posix } from '../../posix/index.mjs';
import { createNetwork } from '../network.mjs';

const [, launcher, guest, socket] = process.argv;
const wasi = new WASI({
  version: 'preview1', returnOnExit: true, args: [guest, socket], preopens: { '/': '/' }
});
const memory = () => instance.exports.memory;
const system = posix(memory, wasi.wasiImport, null, launcher, guest);
const net = createNetwork(memory, { unix: system.unix });
const { instance } = await WebAssembly.instantiate(readFileSync(guest), {
  wasi_snapshot_preview1: system.wasi_snapshot_preview1,
  lmx_posix: system.lmx_posix,
  lmx_tty: system.terminal,
  lmx_net: net.lmx_net
});
try {
  const result = wasi.start(instance);
  if (result === 77) process.exitCode = 77;
  else assert.equal(result, 0);
} finally {
  await net.close();
  system.close();
}
