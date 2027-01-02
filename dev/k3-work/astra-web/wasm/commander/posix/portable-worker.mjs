// Only the asynchronous Node side owns ChildProcess and net.Socket objects.
// The WASI worker can synchronously wait for either without blocking libuv here.
import {workerData} from 'node:worker_threads';
import {spawn,spawnSync} from 'node:child_process';
import fs from 'node:fs';
import net from 'node:net';
import {constants,tmpdir} from 'node:os';
import {join} from 'node:path';
import {once} from 'node:events';
import {getSystemErrorName} from 'node:util';

const {port} = workerData;
const handles = new Map(), children = new Map();
let serial = 0x10000000;
const fail = code => {throw Object.assign(Error(code),{code});};
function add(value) {
  const id = ++serial;
  handles.set(id,value);
  return id;
}
function stream(socket,direction) {
  const state = {socket,direction};
  socket.on('error',e=>{state.error=e.code||'EIO';});
  return state;
}
function waitEvent(emitter,events,ms) {
  return new Promise(resolve=>{
    let timer;
    function done() {
      clearTimeout(timer);
      for (const e of events) emitter.off(e,done);
      resolve();
    }
    for (const e of events) emitter.on(e,done);
    if (ms>=0) timer=setTimeout(done,ms);
  });
}
async function pair() {
  // A private local socket pair gives spawn() two inheritable stream ends
  // without a named FIFO, a shell or a separate copying process.
  const dir = fs.mkdtempSync(join(tmpdir(),'lmx-pipe-'));
  const path = join(dir,'p');
  const server = net.createServer({pauseOnConnect:true,allowHalfOpen:true});
  let writer, reader;
  try {
    server.listen(path);
    await once(server,'listening');
    const accept = once(server,'connection');
    writer = net.createConnection({path,allowHalfOpen:true});
    const [s] = await accept;
    reader=s;
    if (writer.connecting) await once(writer,'connect');
    return [add(stream(reader,'r')),add(stream(writer,'w'))];
  } catch (e) {
    reader?.destroy();writer?.destroy();throw e;
  } finally {
    server.close();
    fs.rmdirSync(dir);
  }
}
async function start({file,argv,env,cwd,io,session,seconds,python}) {
  const stdio=io.map(id=>handles.get(id)?.socket??id);
  let args=argv.slice(1), argv0=argv[0];
  if (session===2) {
    // The detached child already leads a new session. Acquire the slave
    // as controlling terminal before replacing the helper with the command.
    // Keep the interpreter isolated. Only the final application receives
    // the requested environment. The status pipe closes on successful exec.
    stdio.push('pipe','pipe');
    args=['-I','-S','-c',`
import fcntl,json,os,sys,termios
try:
    with os.fdopen(3,"r",encoding="utf-8") as stream:
        env=json.load(stream)
    os.set_inheritable(4,False)
    fcntl.ioctl(0,termios.TIOCSCTTY,0)
    os.execve(sys.argv[1],sys.argv[2:],env)
except OSError as e:
    os.write(4,str(e.errno).encode())
    sys.exit(127)
`,file,...argv];
    file=python;
    argv0=file;
  }
  const child=spawn(file,args,{argv0,cwd,env:session===2?{}:env,detached:!!session,stdio});
  if (seconds) {
    let timer;
    const deadline = Date.now() + seconds*1000;
    function tick() {
      const remaining = deadline - Date.now();
      if (remaining>0) timer=setTimeout(tick,Math.min(remaining,2147483647));
      else child.kill('SIGALRM');
    }
    tick();
    child.once('close',()=>clearTimeout(timer));
  }
  const saved={};
  saved.done=new Promise(resolve=>child.once('exit',(code,signal)=>{
    saved.status=signal ? constants.signals[signal] : (code&255)<<8;
    resolve();
  }));
  await once(child,'spawn');
  if (session===2) {
    child.stdio[3].on('error',()=>{}).end(JSON.stringify(env));
    let error='';
    for await (const data of child.stdio[4]) error+=data.toString();
    if (error) fail(getSystemErrorName(-Number(error)));
  }
  children.set(child.pid,saved);
  return child.pid;
}
async function wait(pid,nowait) {
  const saved=children.get(pid)??fail('ECHILD');
  if (saved.status===undefined) {
    if (nowait) return null;
    await saved.done;
  }
  children.delete(pid);
  return saved.status;
}
async function bind(h,path) {
  if (h.server || h.socket) fail('EINVAL');
  const server = net.createServer({pauseOnConnect:true,allowHalfOpen:true});
  h.queue=[];
  server.on('connection',socket=>{
    if (!h.listening || h.queue.length>=h.backlog) socket.destroy();
    else h.queue.push(stream(socket));
  });
  server.listen(path);
  try {
    await once(server,'listening');
    fs.chmodSync(path,0o600);
    h.server=server;
    server.on('error',e=>{h.error=e.code||'EIO';});
  } catch (e) {server.close();throw e;}
}
function ready(h,events) {
  let flags=h.error ? 8 : 0;
  if (h.server) return flags|((events&1)&&h.queue.length ? 1 : 0);
  const s=h.socket;
  if (!s) return flags|16;
  if ((events&1) && h.direction!=='w') {
    s.read(0);
    if (s.readableLength || s.readableEnded) flags|=1;
  }
  if (s.readableEnded || s.destroyed) flags|=16;
  if ((events&4)&&h.direction!=='r'&&s.writable&&!s.writableNeedDrain) flags|=4;
  return flags;
}
async function poll(h,events,timeout) {
  const flags=ready(h,events);
  if (flags || timeout===0) return flags;
  await waitEvent(h.server||h.socket,h.server ? ['connection','error','close'] :
    ['readable','end','drain','error','close'],timeout);
  return ready(h,events);
}
async function io(h,writing,data,nonblock) {
  const s=h.socket;
  if (!s || (writing ? h.direction==='r' : h.direction==='w')) fail('EBADF');
  if (h.error) fail(h.error);
  if (writing) {
    if (!s.writable) fail('EPIPE');
    if (s.writableNeedDrain) {
      if (nonblock) fail('EAGAIN');
      await waitEvent(s,['drain','error','close'],-1);
      if (!s.writable) fail(h.error||'EPIPE');
    }
    if (nonblock) s.write(data);
    else await new Promise((resolve,reject)=>s.write(data,e=>e?reject(e):resolve()));
    return data.length;
  }
  while (!s.readableLength && !s.readableEnded && !s.destroyed) {
    s.read(0);
    if (!s.readableLength) {
      if (nonblock) fail('EAGAIN');
      await waitEvent(s,['readable','end','error','close'],-1);
    }
  }
  if (h.error) fail(h.error);
  if (!s.readableLength) return Buffer.alloc(0);
  return s.read(Math.min(data,s.readableLength));
}

async function run(op,id,...args) {
  if (op==='pair') return pair();
  if (op==='start') return start(id);
  if (op==='wait') return wait(id,...args);
  if (op==='socket') return add({});
  const h=handles.get(id)??fail('EBADF');
  switch(op) {
    case 'bind': return bind(h,...args);
    case 'listen':
      if (!h.server) fail('EINVAL');
      h.listening=true;h.backlog=Math.max(1,args[0]);return;
    case 'connect': {
      if (h.server || h.socket) fail('EISCONN');
      const socket=net.createConnection({path:args[0],allowHalfOpen:true});
      Object.assign(h,stream(socket));
      await once(socket,'connect');return;
    }
    case 'accept':
      if (!h.listening) fail('EINVAL');
      if (!h.queue.length && !args[0]) await poll(h,1,-1);
      return add(h.queue.shift()??fail('EAGAIN'));
    case 'peer': {
      // Node does not expose SO_PEERCRED. Ask the kernel about the very
      // same socket inherited on descriptor 3, never infer identity by name.
      if (!h.socket) fail('ENOTCONN');
      const result=spawnSync(args[0],['-I','-S','-c',`
import socket,struct,sys
s=socket.socket(fileno=3)
if hasattr(socket,"SO_PEERCRED"):
    pid,uid,gid=struct.unpack("3i",s.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,12))
elif sys.platform=="darwin":
    import ctypes
    u,g=ctypes.c_uint(),ctypes.c_uint()
    if ctypes.CDLL(None).getpeereid(3,ctypes.byref(u),ctypes.byref(g))!=0:
        sys.exit(1)
    uid,gid,pid=u.value,g.value,s.getsockopt(0,2)
else:
    sys.exit(1)
sys.stdout.buffer.write(struct.pack("<IIi",uid,gid,pid))
`], {stdio:['ignore','pipe','ignore',h.socket._handle.fd],env:{}});
      if (result.status!==0 || result.stdout.length!==12) fail('ENOTSUP');
      return result.stdout;
    }
    case 'raw': return (h.socket||h.server)?._handle?.fd ?? fail('EBADF');
    case 'error': return h.error || null;
    case 'poll': return poll(h,...args);
    case 'io': return io(h,...args);
    case 'close':
      handles.delete(id);
      h.server?.close();
      for (const peer of h.queue||[]) peer.socket.destroy();
      h.socket?.destroy();return;
    default: fail('EINVAL');
  }
}
port.on('message',async ({args,state})=>{
  try {port.postMessage({value:await run(...args)});}
  catch(e) {port.postMessage({error:e.code||'EIO'});}
  Atomics.store(state,0,1);Atomics.notify(state,0);
});
