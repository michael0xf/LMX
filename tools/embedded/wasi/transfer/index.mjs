import {Worker} from 'node:worker_threads';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {createConnection} from 'node:net';
import {rootCertificates} from 'node:tls';
import {once} from 'node:events';

let compiled;
export function transferModule() {
  if(!compiled){
    const data=readFileSync(new URL('./transfer.wasm',import.meta.url));
    const info=JSON.parse(readFileSync(new URL('./transfer.json',import.meta.url),'utf8'));
    if(createHash('sha256').update(data).digest('hex')!==info.sha256)throw Error('Transfer WASM digest mismatch');
    compiled=new WebAssembly.Module(data);
  }
  return compiled;
}

// A trusted caller grants a single TCP destination. Node supplies raw bytes.
// HTTP, TLS and certificate checks execute in the guest.
export async function get(input,{ca,klib=false,maxBytes=1048576,module=transferModule()}={}) {
  const url=new URL(input);
  if(!['https:','http:'].includes(url.protocol)||url.username||url.password||url.href.length>16384)
    throw TypeError('Expected bounded HTTP(S) URL without credentials');
  if(!Number.isInteger(maxBytes)||maxBytes<1||maxBytes>1048576)throw RangeError('Invalid response limit');
  const pem=url.protocol==='http:'? Buffer.alloc(0):Buffer.from(ca??rootCertificates.join('\n'));
  if(pem.length>2097152)throw Error('CA bundle too large');
  const socket=createConnection({host:url.hostname.replace(/^\[|\]$/g,''),port:+url.port||(url.protocol==='https:'?443:80)});
  const mailbox=new SharedArrayBuffer(65536+8),status=new Int32Array(mailbox,0,2);
  const shared=Buffer.from(mailbox,8);
  const respond=n=>{
    Atomics.store(status,1,n);
    Atomics.store(status,0,1);
    Atomics.notify(status,0);
  };
  let worker,timer,wait;
  try{
    timer=setTimeout(()=>socket.destroy(Error('Connection timeout')),10000);
    await once(socket,'connect');
    clearTimeout(timer);
    const addresses=[[socket.remoteAddress,socket.remotePort],[socket.localAddress,socket.localPort]];
    const queue=[];
    let done=false,total=0;
    return await new Promise((resolve,reject)=>{
      timer=setTimeout(()=>reject(Error('Transfer timeout')),15000);
      const signal=()=>{if(wait){clearTimeout(wait);wait=null;respond(1);}};
      socket.on('data',bytes=>{
        total+=bytes.length;
        if(total>4194304)return reject(Error('Transfer limit exceeded'));
        queue.push(bytes);
        signal();
      });
      socket.on('error',reject);
      socket.on('end',()=>{done=true;signal();});
      worker=new Worker(new URL('./worker.mjs',import.meta.url),{
        workerData:{url:url.href,ca:pem,mailbox,module,klib,maxBytes},execArgv:[]
      });
      worker.once('error',reject);
      worker.once('exit',code=>reject(Error('Transfer worker exited: '+code)));
      worker.on('message',msg=>{
        if(!Array.isArray(msg))return resolve(Buffer.from(msg.data));
        const [op,n,arg]=msg;
        try{
          switch(op){
            case 0: case 1:{
              const [host,port]=addresses[op];
              if(host.length>=n)return respond(-1);
              shared.fill(0,0,n);
              shared.write(host,0,n,'ascii');
              return respond(port);
            }
            case 2: return socket.write(Buffer.from(shared.subarray(0,n)),err=>err?reject(err):respond(n));
            case 3:{
              if(!queue.length)return respond(done?0:-2);
              const b=queue[0],count=Math.min(n,b.length);
              b.copy(shared,0,0,count);
              if(!arg){
                if(count===b.length)queue.shift();
                else queue[0]=b.subarray(count);
              }
              return respond(count);
            }
            case 4:
              if(queue.length||done)return respond(1);
              if(arg<=0)return respond(0);
              wait=setTimeout(()=>{wait=null;respond(0);},Math.min(arg,10000));
              return;
            case 5: socket.setNoDelay(!!arg);return respond(0);
            case 6: socket.setKeepAlive(!!arg);return respond(0);
            default: return respond(-1);
          }
        }catch(error){reject(error);}
      });
    });
  }finally{
    clearTimeout(wait);
    clearTimeout(timer);
    socket.destroy();
    if(worker)await worker.terminate();
  }
}
