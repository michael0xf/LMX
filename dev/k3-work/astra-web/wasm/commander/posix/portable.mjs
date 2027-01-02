// Linux/macOS host for the trusted Commander. Node handles all normal
// file operations, streams and children. Only the POSIX-specific operations
// below invoke a local helper. No host extension or build tools are loaded.
import fs, {constants as F} from 'node:fs';
import {spawnSync} from 'node:child_process';
import {constants as OS, userInfo, tmpdir} from 'node:os';
import {join} from 'node:path';
import {Worker,MessageChannel,receiveMessageOnPort} from 'node:worker_threads';
import {getSystemErrorName} from 'node:util';
const fail = code => {throw Object.assign(Error(code),{code});};
const virtual = fd => fd>=0x10000000;
const timer = new Int32Array(new SharedArrayBuffer(4));
const text = data => {
  const value=data.toString();
  if (!Buffer.from(value).equals(data)) fail('EILSEQ');
  return value;
};
function cstring(out,value) {
  const data=Buffer.from(value);
  if (data.length>=out.length) fail('ERANGE');
  data.copy(out);out[data.length]=0;
}
function python() {
  // A file manager must not run a helper found in the current directory.
  for (const path of ['/usr/bin/python3','/usr/local/bin/python3','/opt/homebrew/bin/python3'])
    if (fs.existsSync(path)) return path;
  fail('ENOTSUP');
}
function helper(fds,script,...args) {
  const result=spawnSync(python(),['-I','-S','-c',
    'import os,sys,errno\ntry:\n '+script.replaceAll('\n','\n ')+
    '\nexcept OSError as e:\n print(e.errno or errno.EIO);sys.exit(1)',...args.map(String)],
    {stdio:['ignore','pipe','ignore',...fds],env:{}});
  if (result.error) throw result.error;
  if (result.status!==0) {
    const errno=Number(result.stdout);
    fail(errno>0?getSystemErrorName(-errno):'ENOTSUP');
  }
  return result.stdout;
}
const libc='import ctypes as c\nlib=c.CDLL(None,use_errno=True)\n';
const check='\nif rc<0: raise OSError(c.get_errno(),"POSIX")';
// Some systems deny new AF_UNIX listeners. An unlinked FIFO has the
// same kernel pipe semantics and leaves no pathname for another opener.
function fifoPair() {
  const dir=fs.mkdtempSync(join(tmpdir(),'lmx-pipe-')), path=join(dir,'p');
  let first,r,w,created=false;
  try {
    const cmd=fs.existsSync('/usr/bin/mkfifo')?'/usr/bin/mkfifo':'/bin/mkfifo';
    const out=spawnSync(cmd,['-m','600',path],{stdio:'ignore',env:{}});
    if (out.status!==0) fail('ENOTSUP');
    created=true;
    first=fs.openSync(path,F.O_RDONLY|F.O_NONBLOCK);
    w=fs.openSync(path,F.O_WRONLY);
    r=fs.openSync(path,F.O_RDONLY);
    return [r,w];
  } catch(e) {
    if (r!==undefined) fs.closeSync(r);
    if (w!==undefined) fs.closeSync(w);
    throw e;
  } finally {
    if (first!==undefined) fs.closeSync(first);
    if (created) fs.unlinkSync(path);
    fs.rmdirSync(dir);
  }
}
function account(id,group) {
  const name=group?'group':'passwd';
  const entries=fs.readFileSync('/etc/'+name,'utf8').split('\n');
  for (const line of entries) {
    const fields=line.split(':');
    if (fields[0] && fields[2]===String(id)) return fields[0];
  }
  if (!group && id===process.geteuid()) return userInfo().username;
  fail('ENOENT');
}
function waitReady(s,fd,events,ms) {
  if (s?.regular) return events&5;
  if (!s?.master || (events&4))
    return Number(helper([fd],'import select\np=select.poll();p.register(3,int(sys.argv[1]))\n'+
      'v=p.poll(int(sys.argv[2]));print(v[0][1] if v else 0)',events,ms));
  const until=ms<0?Infinity:performance.now()+ms;
  for (;;) {
    if (s.buffer?.length) return events&1;
    const data=Buffer.allocUnsafe(4096);
    try {
      const n=fs.readSync(fd,data,0,data.length,null);
      if (!n) return 16;
      s.buffer=data.subarray(0,n);
      return events&1;
    } catch (e) {
      if (e.code==='EIO') return 16;
      if (e.code!=='EAGAIN') throw e;
      const left=until-performance.now();
      if (left<=0) return 0;
      Atomics.wait(timer,0,0,Math.min(3,left));
    }
  }
}
export function portable() {
  let worker,port,unixFailure,unixAvailable=false;
  function requireUnix() {
    // Node creates its socket only at bind/connect, but NcApi selects
    // sockets or a private FIFO before passing the endpoint to a child.
    // Probe an actual private listener once, and propagate a denied bind
    // at socket creation so the application can choose its FIFO transport.
    if (unixFailure) fail(unixFailure);
    if (unixAvailable) return;
    const dir=fs.mkdtempSync(join(tmpdir(),'lmx-listen-'));
    const fd=rpc('socket');
    try {
      rpc('bind',fd,join(dir,'s'));
      unixAvailable=true;
    } catch(e) {
      if (['EPERM','EACCES','EAFNOSUPPORT'].includes(e.code)) unixFailure=e.code;
      throw e;
    } finally {
      rpc('close',fd);
      fs.rmdirSync(dir);
    }
  }
  const handles=new Map();
  function rpc(...args) {
    if (!worker) {
      const {port1,port2}=new MessageChannel();
      port=port1;
      worker=new Worker(new URL('./portable-worker.mjs',import.meta.url),{
        workerData:{port:port2},transferList:[port2],execArgv:[]});
      worker.unref();port.unref();
    }
    const state=new Int32Array(new SharedArrayBuffer(4));
    port.postMessage({state,args});
    while (!Atomics.load(state,0)) {
      Atomics.wait(state,0,0,1000);
      if (worker.threadId===-1) fail('EIO');
    }
    const reply=receiveMessageOnPort(port)?.message;
    if (!reply) fail('EIO');
    if (reply.error) fail(reply.error);
    return reply.value;
  }
  function track(fd,extra={}) {
    handles.set(fd,{refs:1,...extra});
    return fd;
  }
  function dispatch(op,a,b,c,d,x,y) {
    const h=handles.get(a);
    switch(op) {
      case 1: {
        let r,w;
        try { if (unixFailure) fail(unixFailure); [r,w]=rpc('pair'); unixAvailable=true; }
        catch(e) {
          if (!['EPERM','EACCES','ENOTSUP','EAFNOSUPPORT'].includes(e.code)) throw e;
          unixFailure=e.code;
          [r,w]=fifoPair();
        }
        x.writeInt32LE(track(r));x.writeInt32LE(track(w),4);return 0;
      }
      case 2: {
        python();
        return track(fs.openSync('/dev/ptmx',F.O_RDWR|F.O_NOCTTY|F.O_NONBLOCK),{master:true});
      }
      case 3:case 4:
        helper([a],libc+'rc=lib.'+(op===3?'grantpt':'unlockpt')+'(3)'+check);return 0;
      case 5:
        cstring(x,helper([a],libc+'lib.ptsname.restype=c.c_char_p\nname=lib.ptsname(3)\n'+
          'if not name: raise OSError(c.get_errno(),"ptsname")\nos.write(1,name)'));return 0;
      case 6:
        helper([a],'import fcntl,termios,struct\nfcntl.ioctl(3,termios.TIOCSWINSZ,'+
          'struct.pack("HHHH",int(sys.argv[1]),int(sys.argv[2]),0,0))',b,c);return 0;
      case 7:return Number(helper([a],'print(os.tcgetpgrp(3))'));
      case 8: {
        if (process.platform==='linux') {
          const stat=fs.readFileSync('/proc/self/stat','utf8');
          return Number(stat.slice(stat.lastIndexOf(')')+2).split(' ')[2]);
        }
        return Number(helper([],'print(os.getpgrp())'));
      }
      case 9:
        if (!h) fail('EBADF');
        if (!virtual(a) && !h.master && !h.regular && h.nonblock!==!!b)
          helper([a],'os.set_blocking(3,not int(sys.argv[1]))',b);
        h.nonblock=!!b;return 0;
      case 11: {
        const status=rpc('wait',a,!!b);
        if (status===null) return 0;
        x.writeUInt32LE(status);return a;
      }
      case 12:process.kill(a,b);return 0;
      case 13:return virtual(a)?rpc('poll',a,b,c):waitReady(h,a,b,c);
      case 14:requireUnix();return track(rpc('socket'));
      case 15:case 16:
        rpc(op===15?'bind':'connect',a,text(x.subarray(0,-1)));return 0;
      case 17:rpc('listen',a,b);return 0;
      case 18:return track(rpc('accept',a,h.nonblock));
      case 19:x.set(rpc('peer',a,python()));return 0;
      case 20: {
        const code=rpc('error',a);
        return code ? OS.errno[code]||OS.errno.EIO : 0;
      }
      case 21:
        helper([a],'import base64\nos.mkfifo(base64.b64decode(sys.argv[1]),int(sys.argv[2]),dir_fd=3)',
          x.subarray(0,-1).toString('base64'),b);return 0;
      case 22: {
        // A check followed by rename would race with another file manager.
        const fn=process.platform==='darwin'?'renameatx_np':'renameat2';
        helper([a,b],libc+'import base64\nrc=lib.'+fn+
          '(3,base64.b64decode(sys.argv[1]),4,base64.b64decode(sys.argv[2]),int(sys.argv[3]))'+check,
          x.subarray(0,-1).toString('base64'),y.subarray(0,-1).toString('base64'),fn==='renameat2'?1:4);
        return 0;
      }
      case 23:cstring(x,account(a,b));return 0;
      case 25: {
        if (!h?.regular) fail('ESPIPE');
        const relative=b===0?0n:b===1?h.position:b===2?fs.fstatSync(a,{bigint:true}).size:fail('EINVAL');
        const pos=relative+x.readBigInt64LE();
        if (pos<0n) fail('EINVAL');
        if (pos>BigInt(Number.MAX_SAFE_INTEGER)) fail('EOVERFLOW');
        h.position=pos;
        x.writeBigInt64LE(pos);return 0;
      }
      case 26:if (!h) fail('EBADF');h.refs++;return a;
      case 28:
        if (b===0) return 0;
        return Number(helper([],'print((os.sched_get_priority_max if int(sys.argv[1]) else os.sched_get_priority_min)(int(sys.argv[2])))',a,b));
      default:fail('ENOSYS');
    }
  }
  dispatch.start=(path,args,env,cwd,io,session,seconds)=>{
    const pairs=env.map(value=>{
      const item=text(value), i=item.indexOf('=');
      if (i<1) fail('EINVAL');
      return [item.slice(0,i),item.slice(i+1)];
    });
    return rpc('start',{file:text(path),argv:args.map(text),env:Object.fromEntries(pairs),cwd:text(cwd),
      io,session,seconds,python:session===2?python():undefined});
  };
  dispatch.open=(path,mode,mask)=>{
    const fd=fs.openSync(path,mode,mask);
    try {
      const stat=fs.fstatSync(fd);
      return track(fd,{regular:stat.isFile(),position:0n,nonblock:!!(mode&F.O_NONBLOCK),append:!!(mode&F.O_APPEND)});
    } catch(e) {fs.closeSync(fd);throw e;}
  };
  dispatch.stat=(fd,opts)=>fs.fstatSync(virtual(fd)?rpc('raw',fd):fd,opts);
  dispatch.io=(fd,buffer,writing,offset)=>{
    const h=handles.get(fd);
    if (virtual(fd)) {
      if (offset!==null) fail('ESPIPE');
      const result=rpc('io',fd,writing,writing?Uint8Array.from(buffer):buffer.length,!!h.nonblock);
      if (writing) return result;
      buffer.set(result);return result.length;
    }
    if (h?.master && !writing) {
      if (!h.buffer?.length && !h.nonblock) waitReady(h,fd,1,-1);
      if (h.buffer?.length) {
        const n=h.buffer.copy(buffer);
        h.buffer=h.buffer.subarray(n);
        return n;
      }
    }
    const pos=offset===null && h?.regular ? Number(h.position) : offset;
    const n=(writing?fs.writeSync:fs.readSync)(fd,buffer,0,buffer.length,pos);
    if (offset===null && h?.regular)
      h.position=writing&&h.append ? fs.fstatSync(fd,{bigint:true}).size : h.position+BigInt(n);
    return n;
  };
  dispatch.closeFD=fd=>{
    const h=handles.get(fd);
    if (h && --h.refs>0) return;
    handles.delete(fd);
    if (virtual(fd)) rpc('close',fd);
    else fs.closeSync(fd);
  };
  dispatch.close=()=>{port?.close();worker?.terminate();};
  return dispatch;
}
