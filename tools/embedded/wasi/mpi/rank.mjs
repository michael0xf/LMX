import {workerData} from 'node:worker_threads';
import {WASI} from 'node:wasi';

const {rank, count, code, input, folder, sync, slots, port} = workerData;
const peer = 1 - rank;
let phase = 0;
function rendezvous() {
  ++phase;
  Atomics.store(sync, rank, phase);
  Atomics.notify(sync, rank);
  for (;;) {
    const value = Atomics.load(sync, peer);
    if (value < 0) throw Error('PnetCDF peer failed');
    if (value >= phase) return;
    if (Atomics.wait(sync, peer, value, 10000) === 'timed-out')
      throw Error('PnetCDF collective timeout at phase ' + phase);
  }
}

try {
  const wasi = new WASI({version: 'preview1', preopens: {'/job': folder}, env: {}, returnOnExit: true});
  const imports = wasi.getImportObject();
  const bytes = (ptr, n) => new Uint8Array(instance.exports.memory.buffer, ptr >>> 0, n);
  imports.lmx_mpi = {
    exchange(tag, send, receive, n) {
      if (n < 0 || n > slots[rank].length) throw RangeError('PnetCDF collective size');
      sync[2 + rank] = tag;
      sync[4 + rank] = n;
      if (send && n) slots[rank].set(bytes(send, n));
      rendezvous();
      if (tag !== sync[2 + peer] || n !== sync[4 + peer]) throw Error('PnetCDF mismatched collective');
      if (receive && n) bytes(receive, n).set(slots[peer].subarray(0, n));
      rendezvous(); // peer has consumed the block before it can be reused
    },
    unsupported(ptr) {
      const name = bytes(ptr, 128);
      throw Error('Unsupported local MPI operation: ' + new TextDecoder().decode(name.subarray(0, name.indexOf(0))));
    }
  };
  const instance = new WebAssembly.Instance(code, imports);
  wasi.initialize(instance);
  const {memory, malloc, lmx_pnetcdf} = instance.exports;
  const src = malloc(input.length * 4), dst = malloc((count - input.length) * 4);
  if (!src || !dst) throw Error('PnetCDF allocation failed');
  new Int32Array(memory.buffer, src, input.length).set(input);
  const rc = lmx_pnetcdf(rank, count, src, dst);
  if (rc) throw Error('PnetCDF rank ' + rank + ' returned ' + rc);
  port.postMessage({data: new Int32Array(memory.buffer, dst, count - input.length)});
} catch (e) {
  Atomics.store(sync, rank, -1);
  Atomics.notify(sync, rank);
  port.postMessage({error: String(e.message)});
} finally {
  port.close();
  Atomics.store(sync, 6 + rank, 1);
  Atomics.notify(sync, 6 + rank);
}
