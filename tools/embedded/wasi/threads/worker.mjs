import {WASI} from 'node:wasi';
// Three instances share the heap. Only the main instance runs C constructors.
import {workerData, parentPort} from 'node:worker_threads';
const {module, memory, lane}=workerData;
const wasi = new WASI({version: 'preview1', args: [], env: {}, preopens: {}, returnOnExit: true});
const instance = new WebAssembly.Instance(module, {...wasi.getImportObject(), env: {memory}});
const api = instance.exports;
if (lane>=0) {
  api.__stack_pointer.value=api.stack_top(lane);
  parentPort.postMessage('ready');
  api.serve(lane);
} else {
  wasi.initialize(instance);
  parentPort.on('message',({task,data})=>{
    const output=execute(task,data);
    parentPort.postMessage({result:output,mask:api.stop_pool()});
    parentPort.close();
  });
  parentPort.postMessage('ready');
}

function execute(task,data) {
  if(task==='square') return api.thread_square(data);
  if(task==='squares'){
    const p=api.malloc(8*data.length);
    if(!p) throw Error('Cannot allocate batch');
    new Float64Array(memory.buffer,p,data.length).set(data);
    const n=api.thread_squares(p,data.length);
    if(n!==data.length) throw Error('C worker count mismatch: '+n);
    return Array.from(new Float64Array(memory.buffer,p,n));
  }
  if(task==='parallelCost') {
    const [x,y]=data;
    const n=x.length, p=api.malloc(8*n+8), q=p+4*n, out=q+4*n;
    if(!p) throw Error('Cannot allocate training batch');
    new Float32Array(memory.buffer,p,n).set(x);
    new Float32Array(memory.buffer,q,n).set(y);
    if(api.batch_cost(p,q,n,out)) throw Error('KANN workers unavailable');
    const [serial,parallel]=new Float32Array(memory.buffer,out,2);
    if(!Number.isFinite(serial)||!Number.isFinite(parallel)) throw RangeError('KANN cost overflow');
    return {serial,parallel};
  }
  throw Error('Unknown task');
}
