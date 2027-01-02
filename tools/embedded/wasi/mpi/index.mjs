// Both ranks execute the PnetCDF C library. Only their MPI mailboxes are
// shared. There is no launcher, dynamic library or global MPI configuration.
import {Worker, MessageChannel, receiveMessageOnPort} from 'node:worker_threads';
import {readFileSync, mkdtempSync, rmSync} from 'node:fs';
import {join} from 'node:path';
import {tmpdir} from 'node:os';
import {createHash} from 'node:crypto';

let compiled;
function module() {
  if (!compiled) {
    const bytes = readFileSync(new URL('pnetcdf.wasm', import.meta.url));
    const digest = readFileSync(new URL('pnetcdf.sha256', import.meta.url), 'utf8').trim();
    if (createHash('sha256').update(bytes).digest('hex') !== digest)
      throw Error('PnetCDF WASM digest mismatch');
    compiled = new WebAssembly.Module(bytes);
  }
  return compiled;
}

export function vector(format, values, selected) {
  if (format !== 'pnetcdf' || !Array.isArray(values) || values.length < 2 || values.length > 65536)
    throw TypeError('PnetCDF expects 2 to 65536 int32 values');
  for (const v of values)
    if (!Number.isInteger(v) || (v | 0) !== v) throw TypeError('Expected int32 values');
  const code = selected ?? module(), count = values.length, mid = Math.floor(count / 2);
  const sync = new Int32Array(new SharedArrayBuffer(8 * 4));
  const slots = [0, 1].map(() => new Uint8Array(new SharedArrayBuffer(1048576)));
  const channels = [new MessageChannel(), new MessageChannel()];
  const folder = mkdtempSync(join(tmpdir(), 'lmx-pnetcdf-'));
  const workers = [];
  try {
    for (const rank of [0, 1]) {
      const input = rank ? values.slice(mid) : values.slice(0, mid);
      const port = channels[rank].port2;
      const w = new Worker(new URL('rank.mjs', import.meta.url), {
        execArgv: [], transferList: [port],
        workerData: {rank, count, code, input, folder, sync, slots, port}
      });
      workers.push(w);
      // An unhandled initialization failure cannot dispatch an event while
      // the caller is blocked. Wakeups and errors use the shared status.
      w.on('error', () => { Atomics.store(sync, rank, -1); Atomics.notify(sync, rank); });
    }
    const results = channels.map(({port1}, rank) => {
      if (Atomics.wait(sync, 6 + rank, 0, 30000) === 'timed-out') throw Error('PnetCDF worker timeout');
      const reply = receiveMessageOnPort(port1)?.message;
      if (!reply) throw Error('Missing PnetCDF response');
      return reply;
    });
    const failed = results.find(r => r.error && !r.error.includes('peer failed')) || results.find(r => r.error);
    if (failed) throw Error(failed.error);
    const bytes = readFileSync(join(folder, 'vector.nc'));
    return {bytes, values: [...results[1].data, ...results[0].data]};
  } finally {
    for (const channel of channels) channel.port1.close();
    for (const worker of workers) worker.terminate();
    rmSync(folder, {recursive: true, force: true});
  }
}
