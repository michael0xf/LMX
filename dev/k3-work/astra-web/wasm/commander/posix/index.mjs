// Host services for the trusted file manager. Never attach these imports to
// arbitrary user modules. Like a desktop file manager, Commander has the file
// and process permissions of the user who started it.
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import fs, {constants as F} from 'node:fs';
import {getSystemErrorName} from 'node:util';
import os from 'node:os';
import {portable} from './portable.mjs';


const errors='SUCCESS E2BIG EACCES EADDRINUSE EADDRNOTAVAIL EAFNOSUPPORT EAGAIN EALREADY EBADF EBADMSG EBUSY ECANCELED ECHILD ECONNABORTED ECONNREFUSED ECONNRESET EDEADLK EDESTADDRREQ EDOM EDQUOT EEXIST EFAULT EFBIG EHOSTUNREACH EIDRM EILSEQ EINPROGRESS EINTR EINVAL EIO EISCONN EISDIR ELOOP EMFILE EMLINK EMSGSIZE EMULTIHOP ENAMETOOLONG ENETDOWN ENETRESET ENETUNREACH ENFILE ENOBUFS ENODEV ENOENT ENOEXEC ENOLCK ENOLINK ENOMEM ENOMSG ENOPROTOOPT ENOSPC ENOSYS ENOTCONN ENOTDIR ENOTEMPTY ENOTRECOVERABLE ENOTSOCK ENOTSUP ENOTTY ENXIO EOVERFLOW EOWNERDEAD EPERM EPIPE EPROTO EPROTONOSUPPORT EPROTOTYPE ERANGE EROFS ESPIPE ESRCH ESTALE ETIMEDOUT ETXTBSY EXDEV ENOTCAPABLE'.split(' ');
const errno = code => {const i=errors.indexOf(code);return i>0?i:29;};
const fail = code => {throw Object.assign(new Error(code),{code});};
const guard = (fn,sign=-1) => (...args) => {
    try {return fn(...args)??0;} catch (e) {if (!e.code) throw e;return sign*errno(e.code);}
};
const empty=Buffer.alloc(0), nul=Buffer.from([0]), slash=Buffer.from('/');
const z = b => Buffer.concat([Buffer.from(b),nul]);
const kind=s=>s.isDirectory()?3:s.isFile()?4:s.isSymbolicLink()?7:s.isSocket()?6:
    s.isCharacterDevice()?2:s.isBlockDevice()?1:0;

// Do not enumerate network shares, enter automounts or expose mount options.
// Report the same local volumes as the Linux backend, once per device.
function systemSnapshot() {
    const read=path=>{try{return fs.readFileSync(path,'utf8').trim();}catch{return '';}};
    const fields=path=>new Map(read(path).split('\n').map(line=>line.split(/:\s+/,2)));
    const volumes=[],devices=new Set();
    function add(path,type,readonly) {
        try {
            const stat=fs.statSync(path);
            if(!stat.isDirectory() || devices.has(stat.dev))return;
            const {bsize,blocks,bfree,bavail}=fs.statfsSync(path);
            if(!blocks)return;
            devices.add(stat.dev);
            volumes.push({path,type,readonly,bsize,blocks,bfree,bavail});
        }catch{ /* Volume disappeared or is inaccessible to this process. */ }
    }
    if(process.platform==='linux') {
        for(const line of read('/proc/self/mounts').split('\n')) {
            const [source,mount,type,options]=line.split(' ');
            if(!mount || !type || !options || !mount.startsWith('/'))continue;
            const path=mount.replace(/\\([0-7]{3})/g,(_,v)=>String.fromCharCode(parseInt(v,8)));
            if(/^\/(proc|sys|snap|var\/lib\/docker)\//.test(path) || /^(nfs|autofs|cifs)/.test(type))continue;
            if(path!=='/' && !source.startsWith('/dev/') && !['tmpfs','overlay','zfs'].includes(type))continue;
            add(path,type,options.split(',').includes('ro'));
        }
    }
    if(!volumes.length)add(process.platform==='win32'?process.cwd().slice(0,3):'/');
    const cpus=os.cpus(), total=os.totalmem(), free=os.freemem(), cpu=process.cpuUsage();
    const mem=fields('/proc/meminfo'), status=fields('/proc/self/status');
    const snapshot={volumes,total,free,arch:os.machine(),cpus:cpus.length||os.availableParallelism(),
        model:cpus[0]?.model, load:os.loadavg().map(n=>n.toFixed(2)).join(' / '),
        os:read('/etc/os-release').match(/^PRETTY_NAME="?([^"\n]+)/m)?.[1]||os.version(),
        kernel:os.type()+' '+os.release(),uptime:os.uptime(),pid:process.pid,
        rss:process.memoryUsage.rss(),peak:process.resourceUsage().maxRSS*1024,
        cpu:(cpu.user+cpu.system)/1e6,threads:status.get('Threads'),
        vendor:read('/sys/class/dmi/id/sys_vendor'),product:read('/sys/class/dmi/id/product_name'),
        runtime:'Node.js '+process.versions.node+' · WASI'};
    for(const key of ['Buffers','Cached','Shmem','SwapTotal','SwapFree','MemAvailable','VmSize','VmSwap']) {
        const field=(key.startsWith('Vm')?status:mem).get(key);
        if(field && /^\d+ kB$/.test(field))snapshot[key]=Number.parseInt(field,10)*1024;
    }
    snapshot.available=snapshot.MemAvailable??free;
    if(snapshot.available<=total)snapshot.used=total-snapshot.available;
    if(snapshot.SwapFree<=snapshot.SwapTotal)snapshot.swapUsed=snapshot.SwapTotal-snapshot.SwapFree;
    return z(JSON.stringify(snapshot));
}

export function posix(memory,wasi,addon,launcher,program) {
    const native=portable();
    const {closeFD,stat:fstat}=native;
    function call(op,a=0,b=0,c=0,d=0,x=empty,y=empty) {
        const rc=native(op,a,b,c,d,x,y);
        if(rc<0) fail(getSystemErrorName(rc));
        return rc;
    }
    const bytes=(p,n)=>Buffer.from(memory().buffer,p>>>0,n>>>0);
    const view=()=>new DataView(memory().buffer);
    const put=(p,n)=>view().setUint32(p,n,true);
    const put64=(p,n)=>view().setBigUint64(p,BigInt(n),true);
    function cstr(p) {
        const b=Buffer.from(memory().buffer,p>>>0);
        const end=b.indexOf(0);
        if(end<0) fail('EFAULT');
        return b.subarray(0,end);
    }
    function strings(p) {
        const v=view(),a=[];
        for(let i=0;i<32768;i++) {
            const item=v.getUint32(p+i*4,true);
            if(!item) return a;
            a.push(cstr(item));
        }
        fail('E2BIG');
    }

    const files=new Map(), children=new Set();
    let serial=8192, mask=process.umask(), child=null, nextMode=-1;
    function creationMode(fallback) {
        const mode=(nextMode<0?fallback:nextMode)&~mask;
        nextMode=-1;
        return mode;
    }
    function add(fd,flags=0,path) {
        while(files.has(serial)) serial++;
        const id=serial++;
        files.set(id,{fd,flags,path}); child?.add(id);
        return id;
    }
    const entry=id=>files.get(id)??fail('EBADF');
    const raw=id=>id>=0&&id<3?id:entry(id).fd;
    const root=native.open('/',F.O_RDONLY|F.O_DIRECTORY,0);
    files.set(3,{fd:root,path:slash,flags:0});
    function drop(id) {
        if(id<8192) fail('EBADF');
        const fd=raw(id);
        files.delete(id);child?.delete(id);closeFD(fd);
    }
    // Keep path components as raw bytes. Using the live parent descriptor on
    // Linux preserves openat semantics even if its name changes mid-operation.
    function pathAt(id,name) {
        if (name[0]===47) return name;
        if (id===-2) return Buffer.concat([Buffer.from(process.cwd()),slash,name]);
        const base=id===3?empty:process.platform==='linux'?
            Buffer.from('/proc/self/fd/'+raw(id)):entry(id).path;
        if(!base) fail('ENOTDIR');
        return Buffer.concat([base,slash,name]);
    }
    const stat=(fd,name,noFollow)=>name?
        (noFollow?fs.lstatSync:fs.statSync)(pathAt(fd,name),{bigint:true}):
        fstat(raw(fd),{bigint:true});
    const unix={
        socket:guard(flags=>{
            const fd=call(14);
            try {if(flags&0x4000)call(9,fd,1);return add(fd,flags&0x4000?4:0);}
            catch(e){closeFD(fd);throw e;}
        }),
        bind:guard((fd,path)=>call(15,raw(fd),0,0,0,z(path))),
        connect:guard((fd,path)=>call(16,raw(fd),0,0,0,z(path))),
        listen:guard((fd,backlog)=>call(17,raw(fd),backlog)),
        accept:guard((fd,flags)=>{
            const peer=call(18,raw(fd));
            try {if(flags&0x4000)call(9,peer,1);return add(peer,flags&0x4000?4:0);}
            catch(e){closeFD(peer);throw e;}
        }),
        peercred:guard(fd=>{
            const b=Buffer.alloc(12);call(19,raw(fd),0,0,0,b);
            return {uid:b.readUInt32LE(0),gid:b.readUInt32LE(4),pid:b.readInt32LE(8)};
        }),
        error:guard(fd=>{const n=call(20,raw(fd));return n?errno(getSystemErrorName(-n)):0;})
    };
    function sys(op,a,b,c,d) {
        switch(op) {
        case 1: {
            const fds=Buffer.alloc(8);
            call(1,0,0,0,0,fds);
            put(a,add(fds.readInt32LE(0)));put(a+4,add(fds.readInt32LE(4)));return 0;
        }
        case 2:return add(call(2));
        case 3:case 4:case 7:return call(op,raw(a));
        case 5:return call(5,raw(a),0,0,0,bytes(b,c));
        case 6:return call(6,raw(a),b,c);
        case 8:return call(8);
        case 9:{
            const obj=entry(a);
            switch(b) {
            case 1:return 1;
            case 2:if (!(c&1))fail('EINVAL');return 0;
            case 3:return obj.flags;
            case 4:call(9,obj.fd,Number(!!(c&4)));obj.flags=c;return 0;
            case 1030:return add(call(26,obj.fd),obj.flags,obj.path);
            default:fail('EINVAL');
            }
            break;
        }
        case 11:{
            if(!children.has(a))fail('ECHILD');
            const status=Buffer.alloc(4),pid=call(11,a,c,0,0,status);
            if(pid) {children.delete(pid);if(b)put(b,status.readUInt32LE());}
            return pid;
        }
        case 12:
            if(b!==0 && !children.has(Math.abs(a)))fail('ESRCH');
            return call(12,a,b);
        case 13:{
            const flags=call(13,raw(a),(b&1)|((b&2)<<1),c);
            return (flags&1)|((flags&4)>>1)|((flags&56)<<9);
        }
        case 21:return call(21,raw(a),c&~mask,0,0,z(cstr(b)));
        case 22:return call(22,raw(a),raw(c),0,0,z(cstr(b)),z(cstr(d)));
        case 28:return call(28,a,b);
        case 30:child=new Set();return 0;
        case 31:for(const id of child)drop(id);child=null;return 0;
        case 32:raw(a);return 0;
        case 33:return process.pid;
        case 34:return process.geteuid();
        case 35:{const prev=mask; mask=a&511;return prev;}
        case 36:fs.fchmodSync(raw(a),b&511);return 0;
        case 37:nextMode=a===-1?-1:a&511;return 0;
        case 38:{
            if (!process.env.DISPLAY || a<=0) return -1;
            const start=(BigInt(c>>>0)<<32n)|BigInt(b>>>0);
            const child=spawnSync(process.execPath,['--no-addons',
                fileURLToPath(new URL('./focus.mjs',import.meta.url)),String(a),String(start)],
                {timeout:3000,stdio:'ignore'});
            return child.status===0 ? 1 : child.status===2 ? -2 : -1;
        }
        default:fail('ENOSYS');
        }
    }
    let snapshot;
    const lmx_posix={
        snapshot:guard((address,capacity)=>{
            if(!address && !capacity) {
                snapshot=systemSnapshot();
                return snapshot.length;
            }
            if(!snapshot || capacity!==snapshot.length)fail('EINVAL');
            const n=snapshot.copy(bytes(address,capacity));
            snapshot=null;
            return n;
        }),
        sys:guard(sys),
        utc_offset(seconds) {
            const minutes=new Date(Number(seconds)*1000).getTimezoneOffset();
            return Number.isFinite(minutes) ? -60*minutes : 0x7fffffff;
        },
        workdir:guard((p,n)=>{
            const dir=z(process.cwd());
            if(dir.length>n)fail('ERANGE');
            dir.copy(bytes(p,n));
        }),
        start:guard((file,argumentsPtr,envPtr,cwd,io,session,seconds)=>{
            if(!child)fail('EPERM');
            let path=cstr(file),args=strings(argumentsPtr);
            const env=strings(envPtr);
            if(path.toString()==='/proc/self/exe') {
                path=Buffer.from(process.execPath);
                args=[path,Buffer.from('--no-addons'),Buffer.from('--no-warnings'),Buffer.from(launcher),...args.slice(1)];
            }
            const fds=[0,4,8].map(i=>raw(view().getInt32(io+i,true)));
            const pid=native.start(path,args,env,cwd?cstr(cwd):Buffer.from(process.cwd()),fds,session,seconds>>>0);
            children.add(pid);return pid;
        }),
        account:guard((id,type,p,n)=>call(23,id,type,0,0,bytes(p,n))),
        metadata:guard((fd,path,flags,p)=>{
            const s=stat(fd,path?cstr(path):null,flags&1);
            const values=[s.dev,s.ino,s.mode,s.nlink,s.uid,s.gid,s.size,s.blksize,s.blocks];
            for(const t of [s.atimeNs,s.mtimeNs,s.ctimeNs]) values.push(t/1000000000n,t%1000000000n);
            values.forEach((n,i)=>put64(p+8*i,n));
        })
    };

    function times(s,at,mt,flags) {
        if((flags&3)===3 || (flags&12)===12 || flags&~15) fail('EINVAL');
        const now=Date.now()/1000;
        return [flags&2?now:Number(flags&1?at:s.atimeNs)/1e9,
                flags&8?now:Number(flags&4?mt:s.mtimeNs)/1e9];
    }
    const fsCalls={
        path_open(dir,lookup,p,n,of,rights,inherit,flags,out) {
            const name=bytes(p,n),path=pathAt(dir,name);
            if(name.includes(0))fail('EINVAL');
            const access=Number(rights&66n);
            const mode=(access===66?F.O_RDWR:access===64?F.O_WRONLY:F.O_RDONLY)|
                (lookup&1?0:F.O_NOFOLLOW)|(of&1?F.O_CREAT:0)|(of&2?F.O_DIRECTORY:0)|
                (of&4?F.O_EXCL:0)|(of&8?F.O_TRUNC:0)|(flags&1?F.O_APPEND:0)|
                (flags&4?F.O_NONBLOCK:0)|(F.O_NOCTTY??0);
            // WASI libc itself can issue exclusive opens without a mode
            // (mkstemp). Default those to private creation.
            const permissions=(of&1)?creationMode(of&4?0o600:0o666):0;
            const fd=native.open(path,mode,permissions);
            put(out,add(fd,flags,path));
        },
        // mkdtemp also bypasses the application's mkdir wrapper.
        path_create_directory(dir,p,n){fs.mkdirSync(pathAt(dir,bytes(p,n)),{mode:creationMode(0o700)});},
        path_remove_directory(dir,p,n){fs.rmdirSync(pathAt(dir,bytes(p,n)));},
        path_unlink_file(dir,p,n){fs.unlinkSync(pathAt(dir,bytes(p,n)));},
        path_rename(dir,p,n,dest,q,k){fs.renameSync(pathAt(dir,bytes(p,n)),pathAt(dest,bytes(q,k)));},
        path_link(dir,flags,p,n,dest,q,k){fs.linkSync(pathAt(dir,bytes(p,n)),pathAt(dest,bytes(q,k)));},
        path_symlink(p,n,dir,q,k){fs.symlinkSync(bytes(p,n),pathAt(dir,bytes(q,k)));},
        path_readlink(dir,p,n,q,len,out){
            const path=pathAt(dir,bytes(p,n));
            const target=program && path.toString()==="/proc/self/exe"?Buffer.from(program):fs.readlinkSync(path,{encoding:"buffer"});
            put(out,target.copy(bytes(q,len)));
        },
        path_filestat_get(dir,flags,p,n,out){writeStat(stat(dir,bytes(p,n),!(flags&1)),out);},
        fd_filestat_get(id,out){writeStat(stat(id),out);},
        path_filestat_set_times(dir,lookup,p,n,at,mt,flags) {
            const name=bytes(p,n),path=pathAt(dir,name),follow=lookup&1;
            const pair=times(stat(dir,name,!follow),at,mt,flags);
            if(flags)(follow?fs.utimesSync:fs.lutimesSync)(path,...pair);
        },
        fd_filestat_set_times(id,at,mt,flags) {
            const pair=times(stat(id),at,mt,flags);
            if(flags)fs.futimesSync(raw(id),...pair);
        },
        fd_filestat_set_size(id,n){fs.ftruncateSync(raw(id),Number(n));},
        fd_fdstat_get(id,p){
            const f=entry(id);
            bytes(p,24).fill(0);bytes(p,1)[0]=kind(fstat(f.fd));
            view().setUint16(p+2,f.flags,true);
            put64(p+8,0x3fffffffn);put64(p+16,0x3fffffffn);
        },
        fd_fdstat_set_flags(id,flags){sys(9,id,4,flags);},
        fd_close:drop,
        fd_sync(id){fs.fsyncSync(raw(id));},
        fd_datasync(id){fs.fdatasyncSync(raw(id));},
        fd_seek(id,offset,whence,p){put64(p,offset);call(25,raw(id),whence,0,0,bytes(p,8));},
        fd_tell(id,p){fsCalls.fd_seek(id,0n,1,p);},
        fd_read(id,p,n,out){transfer(id,p,n,out,false);},
        fd_write(id,p,n,out){transfer(id,p,n,out,true);},
        fd_pread(id,p,n,pos,out){transfer(id,p,n,out,false,Number(pos));},
        fd_pwrite(id,p,n,pos,out){transfer(id,p,n,out,true,Number(pos));},
        fd_readdir(id,p,capacity,cookie,out) {
            const dir=entry(id);
            if(!cookie || !dir.items)dir.items=fs.readdirSync(pathAt(id,Buffer.from('.')),{withFileTypes:true,encoding:'buffer'});
            let total=0;
            for(let i=Number(cookie);i<dir.items.length && total<capacity;i++) {
                const item=dir.items[i],header=Buffer.alloc(24);
                header.writeBigUInt64LE(BigInt(i+1));header.writeUInt32LE(item.name.length,16);
                header[20]=kind(item);
                total+=header.copy(bytes(p+total,capacity-total));
                total+=item.name.copy(bytes(p+total,capacity-total));
            }
            put(out,total);
        }
    };
    function writeStat(s,p) {
        [s.dev,s.ino,kind(s),s.nlink,s.size,s.atimeNs,s.mtimeNs,s.ctimeNs].forEach((n,i)=>put64(p+8*i,n));
    }
    function transfer(id,p,n,out,writing,offset=null) {
        let done=0;
        for(let i=0;i<n;i++) {
            const v=view(),start=v.getUint32(p+8*i,true),len=v.getUint32(p+8*i+4,true);
            if(!len)continue;
            const pos=offset===null?null:offset+done;
            const got=native.io(raw(id),bytes(start,len),writing,pos);
            done+=got;if(got<len)break;
        }
        put(out,done);
    }
    const system={...wasi};
    for (const [key,fn] of Object.entries(fsCalls)) {
        const wrapped=guard(fn,1);
        system[key]=(...args)=>key.startsWith('fd_')&&args[0]<3?wasi[key](...args):wrapped(...args);
    }
    function close() {
        for(const f of files.values())try{closeFD(f.fd);}catch{}
        files.clear();
        for(const pid of children) {
            try{call(12,pid,9);}catch{}
            try{call(11,pid,0,0,0,Buffer.alloc(4));}catch{}
        }
        children.clear();native.close();
    }
    const terminal={
        raw(mode) {
            if(!process.stdin.isTTY)return -1;
            if(mode>=0)process.stdin.setRawMode(Boolean(mode));
            return Number(process.stdin.isRaw);
        },
        size:()=>process.stdout.isTTY?(process.stdout.rows<<16)|process.stdout.columns:0,
        poll:guard(timeout=>call(13,0,1,timeout)&1)
    };
    return {unix,lmx_posix,wasi_snapshot_preview1:system,terminal,close};
}
