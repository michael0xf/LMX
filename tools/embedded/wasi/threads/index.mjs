// Real C library kernels on shared memory. The parent owns timeout and cleanup.
import {Worker} from 'node:worker_threads';
import {readFile} from 'node:fs/promises';

let kernel;
async function run(task,data) {
  kernel??=readFile(new URL('./pool.wasm',import.meta.url)).then(WebAssembly.compile);
  const module=await kernel;
  const memory=new WebAssembly.Memory({initial:128, maximum:1024, shared:true});
  const group=[];
  let timer;
  try {
    return await new Promise((resolve,reject)=>{
      timer=setTimeout(()=>reject(Error('C worker timeout')),30000);
      let ready=0;
      for (let lane=-1;lane<2;lane++) {
        const w=new Worker(new URL('./worker.mjs',import.meta.url),{
          workerData:{module,memory,lane},execArgv:[]
        });
        group.push(w);
        w.once('error',reject);
        w.once('exit',code=>{ if(code) reject(Error('C worker failed: '+code)); });
        w.on('message',m=>{
          if(m==='ready'){
            if(++ready===3)group[0].postMessage({task,data});
          } else if (lane!==-1 || m.mask!==(task==='squares'?3:1)) {
            reject(Error('Incorrect C thread completion mask'));
          } else resolve(m.result);
        });
      }
    });
  } finally {
    clearTimeout(timer);
    await Promise.all(group.map(w=>w.terminate()));
  }
}
const numbers=(xs,cap)=>Array.isArray(xs)&&xs.length<=cap&&Array.from(xs).every(Number.isFinite);
export function square(x) {
  if(!Number.isInteger(x)||Math.abs(x)>46340) throw RangeError('Expected integer up to 46340 in magnitude');
  return run('square',x);
}
export function squares(xs) {
  if(!numbers(xs,65536)||xs.some(n=>!Number.isFinite(n*n))) throw RangeError('Invalid batch');
  return xs.length ? run('squares',xs) : [];
}
export function batchCost([x,y]) {
  if(!numbers(x,4096)||!numbers(y,4096)||x.length<2||x.length!==y.length)
    throw RangeError('Expected two equally sized arrays of 2 to 4096 numbers');
  return run('parallelCost',[x,y]);
}
