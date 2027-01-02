import {Worker} from 'node:worker_threads';
import {resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import {openLibraries} from './libraries.mjs';
import {system} from './system/index.mjs';
import {endpoint,parseIP,sha256} from './network.mjs';
import {vector} from './scientific.mjs';
import {parallel,runProcess} from './workers/index.mjs';

export async function services({processes=new Map(), audio=false, science=false}={}) {
  const libs=await openLibraries();
  const sys=system(libs);
  const operations=new Map([
    ['parseIP',parseIP],['endpoint',endpoint],['sha256',sha256],
    ['hex',s=>Buffer.from(s).toString('hex')],
    ['sqlite',sql=>libs.sql(sql)],
    ['crc32',text=>libs.crc32(Buffer.from(text))],
    ['xml',text=>libs.validXML(text)],
    ['normalCDF',x=>libs.exports.lmx_cephes_ndtr(Number(x))],
    ['parallel',s=>parallel(JSON.parse(s))]
  ]);
  if (processes.size) operations.set('process',s=>runProcess(processes,JSON.parse(s)));
  for (const name of ['basename','nextChar','base64','encodeURL','bsonJSON','validName','color'])
    operations.set(name,sys[name]);
  for (const name of ['surface','squares','atomicAdd','square','jit'])
    operations.set(name,s=>sys[name](JSON.parse(s)));
  operations.set('parallelCost',s=>sys.batchCost(JSON.parse(s)));
  operations.set('scalePCM',s=>sys.scalePCM(...JSON.parse(s)));
  if (audio) {
    if (typeof audio!=='function') throw TypeError('Supply an audio(samples, rate) callback for your device');
    operations.set('playPCM',s=>{
      const [samples,rate]=JSON.parse(s);
      if(!Number.isInteger(rate)||rate<8000||rate>192000||!Array.isArray(samples)||samples.length>65536||
         samples.some(x=>x!==(x<<16>>16)))throw TypeError('Invalid PCM block');
      return audio(Int16Array.from(samples),rate);
    });
  }
  if (science) operations.set('vector',s=>{
    const result=vector(...JSON.parse(s));
    return {values:result.values,base64:result.bytes.toString('base64')};
  });
  return operations;
}

// Give the LMX program only the operations explicitly registered by the host.
// Host pointers, paths and authority to launch commands do not cross this API.
export function runProgram(directory,operations,args=[]) {
  const mailbox=new SharedArrayBuffer(1048576+8);
  const state=new Int32Array(mailbox,0,2);
  const buffer=new Uint8Array(mailbox,8);
  return new Promise((resolveRun,reject)=>{
    const worker=new Worker(new URL('./guest.mjs',import.meta.url), {
      workerData:{directory:resolve(directory),args,mailbox},
      resourceLimits:{stackSizeMb:64},execArgv:[]
    });
    worker.on('error',reject);
    worker.on('exit',resolveRun);
    worker.on('message',async ({op,value})=>{
      let result,status=1;
      try {
        if (op!=='has' && !operations.has(op)) throw Error('Unavailable service: '+op);
        const r=op==='has'?operations.has(value):await operations.get(op)(value);
        result=Buffer.from(typeof r==='string'?r:JSON.stringify(r));
        if (result.length>=buffer.length || result.includes(0)) throw Error('Expected UTF-8 below 1 MiB without NUL');
      } catch(e) {
        status=-1;
        result=Buffer.from(String(e.message || 'Service error')).subarray(0,1024);
      }
      buffer.set(result);
      Atomics.store(state,1,result.length);
      Atomics.store(state,0,status);
      Atomics.notify(state,0);
    });
  });
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const args=process.argv.slice(2);
  if (args[0]==='--host') args.shift(); // Legacy CLI spelling.
  const directory=args.shift();
  if (!directory) throw Error('node abi/full/run.mjs [--host] PROGRAM_DIRECTORY [ARGS...]');
  process.exitCode=await runProgram(directory,await services(),args);
}
