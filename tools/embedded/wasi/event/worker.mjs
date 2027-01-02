import {WASI} from 'node:wasi';
import {parentPort, workerData} from 'node:worker_threads';

const {lane, code, memory} = workerData;
// Data and heap are shared. Only the coordinator runs C constructors.
const wasi = new WASI({version: 'preview1', args: [], env: {}, preopens: {}, returnOnExit: true});
const api = new WebAssembly.Instance(code, {...wasi.getImportObject(), env: {memory}}).exports;
api.__stack_pointer.value = api.stack_top(lane);
parentPort.once('message', ({lock, buffer, data, length}) => {
  if (api.lock_try(lock) === 0) throw Error('Evbuffer mutex did not exclude another worker');
  parentPort.postMessage('blocked');
  const bytes = new Uint8Array(memory.buffer, data, length);
  for (let pos = 0; pos < length;) {
    const end = bytes.indexOf(10, pos) + 1;
    if (!end) throw Error('Missing line separator');
    if (api.lock_enter(lock)) throw Error('Cannot lock evbuffer');
    try {
      if (api.evbuffer_add(buffer, data + pos, end - pos)) throw Error('Evbuffer append failed');
    } finally {
      if (api.lock_leave(lock)) throw Error('Cannot unlock evbuffer');
    }
    pos = end;
  }
  parentPort.postMessage('done');
});
parentPort.postMessage('ready');
