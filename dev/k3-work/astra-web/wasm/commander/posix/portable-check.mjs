// The launcher passes the same memory callback and WASI import object.
import fs from 'node:fs';
import assert from 'node:assert/strict';
import {join} from 'node:path';
import {tmpdir} from 'node:os';
import {posix} from './index.mjs';

const root=fs.mkdtempSync(join(tmpdir(),'commander-posix-'));
const file=join(root,'test.txt');
const mem=new WebAssembly.Memory({initial:1});
const buf=Buffer.from(mem.buffer);
const host=posix(()=>mem,{},null,process.argv[1]);
const {wasi_snapshot_preview1:api,lmx_posix:{sys}}=host;
function path(name) { return [3,128,buf.write(name,128)]; }
function vector(data) {
  const n=buf.write(data,4096);
  buf.writeUInt32LE(4096,256);buf.writeUInt32LE(n,260);
  return [256,1,264];
}

try {
  const query=host.lmx_posix.snapshot;
  const snapshotSize=query(0,0);
  assert(snapshotSize>0 && snapshotSize+32<=buf.length);
  assert.equal(query(32,snapshotSize),snapshotSize);
  assert.equal(buf[31+snapshotSize],0);
  const status=JSON.parse(buf.toString('utf8',32,31+snapshotSize));
  assert.equal(status.pid,process.pid);
  assert(status.total>0 && status.free>=0 && status.cpus>0 && status.rss>0);
  assert(status.volumes.length && status.volumes.some(v=>v.bsize>0 && v.blocks>0 && v.bfree>=v.bavail));
  assert(status.kernel && status.arch && status.model);
  assert(query(32,snapshotSize)<0); // The snapshot was consumed.
  const original=sys(35,0o027);
  assert.equal(sys(37,0o777),0);
  assert.equal(api.path_create_directory(...path(join(root,'dir'))),0);
  assert.equal(fs.statSync(join(root,'dir')).mode&511,0o750&~process.umask());
  assert.equal(sys(37,0o600),0);
  const [at,p,n]=path(file);
  assert.equal(api.path_open(at,0,p,n,5,66n,0n,0,32),0);
  const id=buf.readInt32LE(32);
  assert.equal(fs.statSync(file).mode&511,0o600&~process.umask());
  assert.equal(sys(36,id,0o640),0);
  assert.equal(fs.statSync(file).mode&511,0o640);
  assert.equal(sys(35,original),0o027);

  assert.equal(api.fd_write(id,...vector('abcde')),0);
  assert.equal(api.fd_seek(id,-2n,2,32),0);
  assert.equal(buf.readBigUInt64LE(32),3n);
  const dup=sys(9,id,1030,0);
  assert.ok(dup>=8192 && dup!==id);
  assert.equal(api.fd_pread(dup,256,1,0n,264),0);
  assert.equal(buf.toString('ascii',4096,4101),'abcde');
  assert.equal(api.fd_read(id,...vector('----')),0);
  assert.equal(buf.readUInt32LE(264),2);
  assert.equal(buf.toString('ascii',4096,4098),'de');
  assert.equal(api.fd_tell(dup,32),0);
  assert.equal(buf.readBigUInt64LE(32),5n);
  assert.equal(api.fd_close(id),0);
  const stamp=1700000000000000000n;
  assert.equal(api.fd_filestat_set_times(dup,stamp,stamp,5),0);
  assert.equal(fs.statSync(file,{bigint:true}).mtimeNs,stamp);
  assert.equal(api.fd_close(dup),0);
  assert.equal(api.path_filestat_set_times(3,1,p,n,0n,stamp+1000000000n,4),0);
  const stat=fs.statSync(file,{bigint:true});
  assert.equal(stat.atimeNs,stamp);
  assert.equal(stat.mtimeNs,stamp+1000000000n);
  const symlink=join(root,'link');
  fs.symlinkSync(file,symlink);
  const [,sp,sn]=path(symlink);
  assert.equal(api.path_filestat_set_times(3,0,sp,sn,stamp,stamp,5),0);
  assert.equal(fs.lstatSync(symlink,{bigint:true}).mtimeNs,stamp);
  assert.equal(fs.statSync(file,{bigint:true}).mtimeNs,stat.mtimeNs);
  console.log('Portable mode, fchmod, seek, dup, positional reads and timestamps passed');
} finally {
  host.close();
  fs.rmSync(root,{recursive:true,force:true});
}
