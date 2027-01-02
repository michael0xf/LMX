import { readFileSync } from 'node:fs';
import { isMainThread, Worker, workerData, parentPort } from 'node:worker_threads';
import { WASI } from 'node:wasi';
import { createNetwork } from '../network.mjs';
import { checkTransfer } from '../../../../../../../tools/embedded/wasi/transfer/check.mjs';

if (isMainThread) {
  // One long-lived reactor must handle repeated transfers to different ports.
  const worker = new Worker(new URL(import.meta.url), {
    workerData: new WebAssembly.Module(readFileSync(process.argv[2])), execArgv: []
  });
  try {
    await checkTransfer(async (url, options = {}) => {
      const target = new URL(url);
      if (!['http:', 'https:'].includes(target.protocol)) throw new Error('Expected HTTP URL');
      return new Promise((resolve, reject) => {
        worker.once('error', reject);
        worker.once('message', ({ result, error }) => {
          worker.off('error', reject);
          if (error) reject(new Error(error));
          else resolve(Buffer.from(result));
        });
        worker.postMessage({ url: target.href, ...options });
      });
    });
    console.log('Commander curl and kurl: repeated HTTP transfers, bounded output and truncated body passed');
  } finally {
    await worker.terminate();
  }
} else {
  const wasi = new WASI({ version: 'preview1' });
  const net = createNetwork(() => e.memory);
  const instance = new WebAssembly.Instance(workerData, {
    ...wasi.getImportObject(), lmx_net: net.lmx_net, lmx_transfer: net.lmx_transfer
  });
  const e = instance.exports;
  wasi.initialize(instance);
  parentPort.on('message', ({ url, ca = [], klib, maxBytes = 1048576 }) => {
    const request = Buffer.from(url + '\0');
    const input = e.malloc(request.length), pem = e.malloc(ca.length + 1);
    const output = e.malloc(maxBytes + 1);
    if (!input || !pem || !output) throw new Error('allocation failed');
    try {
      new Uint8Array(e.memory.buffer, input, request.length).set(request);
      new Uint8Array(e.memory.buffer, pem, ca.length).set(ca);
      const n = e.wt_read(input, pem, ca.length, output, maxBytes + 1, +klib);
      if (n < 0) parentPort.postMessage({ error: 'request failed: ' + n });
      else if (n > maxBytes) parentPort.postMessage({ error: 'too large' });
      else parentPort.postMessage({ result: new Uint8Array(e.memory.buffer, output, n) });
    } finally {
      e.free(input);
      e.free(pem);
      e.free(output);
    }
  });
}
