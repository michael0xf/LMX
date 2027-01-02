import {workerData,parentPort} from 'node:worker_threads';
import {WASI} from 'node:wasi';

const {mailbox,module,url,ca,klib,maxBytes}=workerData;
const status=new Int32Array(mailbox,0,2);
const shared=new Uint8Array(mailbox,8);
let e;
function io(op,ptr,count,arg) {
  const n=Math.min(count>>>0,shared.length);
  const region=new Uint8Array(e.memory.buffer,ptr>>>0,n);
  if(op===2)shared.set(region);
  Atomics.store(status,0,0);
  parentPort.postMessage([op,n,arg]);
  if(Atomics.wait(status,0,0,15000)==='timed-out')throw Error('TCP bridge timeout');
  const r=Atomics.load(status,1);
  if(op<=1)region.set(shared.subarray(0,n));
  else if(op===3 && r>0)region.set(shared.subarray(0,r));
  return r;
}
const wasi=new WASI({version:'preview1',args:[],env:{},preopens:{},returnOnExit:true});
const instance=new WebAssembly.Instance(module,{...wasi.getImportObject(),lmx_transfer:{io}});
e=instance.exports;
wasi.initialize(instance);
function alloc(n){
  const p=e.malloc(n)>>>0;
  if(!p)throw Error('Transfer allocation failed');
  return p;
}
const request=Buffer.from(url+'\0');
const p=alloc(request.length), cert=alloc(ca.length+1), result=alloc(maxBytes+1);
new Uint8Array(e.memory.buffer,p,request.length).set(request);
new Uint8Array(e.memory.buffer,cert,ca.length).set(ca);
const bytes=e.wt_read(p,cert,ca.length,result,maxBytes+1,+klib);
if(bytes<0)throw Error((klib?'kurl':'curl')+' request failed: '+bytes);
if(bytes>maxBytes)throw Error('Response too large');
parentPort.postMessage({data:new Uint8Array(e.memory.buffer,result,bytes)});
