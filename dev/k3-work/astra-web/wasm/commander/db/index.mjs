// Network access is granted only to the trusted, packaged Commander.
// Keep JS sockets off the synchronous WASI thread. Never retry a timed-out write.
import { Worker, MessageChannel, receiveMessageOnPort } from 'node:worker_threads';
import { resolve } from 'node:path';

export function databaseImports(memory, abi, pendingEscape = () => false) {
  let worker, port, reply, failed = false;
  function close() {
    failed = true;
    port?.close();
    worker?.terminate();
  }
  function start() {
    const {port1, port2} = new MessageChannel();
    port = port1;
    worker = new Worker(new URL('./worker.mjs', import.meta.url), {
      workerData: {abi: resolve(abi), port: port2}, transferList: [port2], execArgv: [], env: {}
    });
    worker.on('error', close);
    worker.unref();
    port.unref();
  }
  return {
    interrupted() { return pendingEscape() ? 1 : 0; },
    request(ptr, length) {
      reply = undefined;
      if (failed || length < 5 || length > 32 * 1024 * 1024) return -1;
      try {
        if (!worker) start();
        const state = new Int32Array(new SharedArrayBuffer(4));
        const data = new Uint8Array(memory().buffer, ptr >>> 0, length).slice();
        port.postMessage({data, state}, [data.buffer]);
        Atomics.wait(state, 0, 0, 35000);
        if (Atomics.load(state, 0) !== 1) { close(); return -1; }
        reply = receiveMessageOnPort(port)?.message;
        return reply?.length ?? -1;
      } catch { close(); return -1; }
    },
    receive(ptr, length) {
      if (!reply || length !== reply.length) return -1;
      new Uint8Array(memory().buffer, ptr >>> 0, length).set(reply);
      reply = undefined;
      return length;
    },
    close
  };
}
