// The guest runs in its own worker. A synchronous LMX call waits here while
// the Node event loop continues to service its promise, I/O or other workers.
import {parentPort,workerData} from 'node:worker_threads';
import {readFileSync,writeSync} from 'node:fs';
import {join} from 'node:path';
import {System} from '../../wasi.mjs';

const {directory,args,mailbox} = workerData;
const state = new Int32Array(mailbox,0,2);
const bytes = new Uint8Array(mailbox,8);
const utf8 = new TextDecoder('utf-8',{fatal:true});
const system = new System({
  args:['/lmx',...args],
  files:{'/lmx.lmx':readFileSync(join(directory,'lmx.lmx'))},
  out:(data,fd)=>writeSync(fd,data)
});

function call(key,n,input,len,output,capacity) {
  if ((n>>>0)>128 || (len>>>0)>bytes.length || (capacity>>>0)>bytes.length || !capacity)
    throw Error('Invalid LMX call length');
  const op=utf8.decode(system.bytes(key>>>0,n));
  const value=utf8.decode(system.bytes(input>>>0,len));
  const dest=system.bytes(output>>>0,capacity);
  Atomics.store(state,0,0);
  parentPort.postMessage({op,value});
  if (Atomics.wait(state,0,0,120000)==='timed-out') throw Error('LMX service timed out: '+op);
  const size=Atomics.load(state,1);
  dest[0]=0;
  if (size>=capacity) return -2;
  dest.set(bytes.subarray(0,size));
  dest[size]=0;
  return Atomics.load(state,0)===1 ? size : -1;
}
const {instance}=await WebAssembly.instantiate(readFileSync(join(directory,'lmx.wasm')),
    {...system.imports,lmx:{call}});
process.exitCode=system.start(instance);
