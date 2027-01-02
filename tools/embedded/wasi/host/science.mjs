// Linux x86-64. HDF5 identifiers and size_t are 64-bit on this target.
// The files read back below are always created in a new private directory.
import {join} from 'node:path';
import {mkdtempSync, rmSync, readFileSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';

export function science(lib) {
  const call = (sig, ...args) => lib.func(sig)(...args);
  function checked(sig, ...args) {
    const rc = call(sig,...args);
    if (rc == null || (typeof rc !== 'object' && rc < 0)) throw Error(sig + ' failed: ' + rc);
    return rc;
  }
  const release = (sig,p) => checked(sig,p);
  const h5close = id => release('int H5Fclose(int64_t)', id);

  function hdf5(file, source, dest) {
    const id = checked('int64_t H5Fcreate(str,uint32_t,int64_t,int64_t)', file,2,0,0);
    try {
      checked('int H5LTmake_dataset_int(int64_t,str,int,void *,void *)',
              id,'values',1,new BigUint64Array([BigInt(source.length)]),source);
    } finally { h5close(id); }
    const input = checked('int64_t H5Fopen(str,uint32_t,int64_t)',file,0,0);
    try {
      checked('int H5LTread_dataset_int(int64_t,str,void *)',input,'values',dest);
    } finally { h5close(input); }
  }

  function mat(file, source, dest) {
    const id = checked('void *Mat_CreateVer(str,void *,int)',file,null,0x100);
    try {
      const entry = checked('void *Mat_VarCreate(str,int,int,int,void *,void *,int)',
                            'values',6,9,2,new BigUint64Array([1n,BigInt(source.length)]),new Float64Array(source),0);
      try {
        if (call('int Mat_VarWrite(void *,void *,int)',id,entry,0)) throw Error('MAT write');
      } finally { call('void Mat_VarFree(void *)', entry); }
    } finally { release('int Mat_Close(void *)', id); }
    const input = checked('void *Mat_Open(str,int)',file,0);
    try {
      const item = checked('void *Mat_VarReadInfo(void *,str)',input,'values');
      try {
        const data = new Float64Array(dest.length);
        if (call('int Mat_VarReadDataLinear(void *,void *,void *,int,int,int)',input,item,data,0,1,dest.length))
          throw Error('MAT read');
        dest.set(data);
      } finally { call('void Mat_VarFree(void *)',item); }
    } finally { release('int Mat_Close(void *)',input); }
  }

  function netcdf(file, source, dest) {
    const id = new Int32Array(1), dim = new Int32Array(1), v = new Int32Array(1);
    checked('int nc_create(str,int,void *)',file,0,id);
    try {
      checked('int nc_def_dim(int,str,size_t,void *)',id[0],'n',source.length,dim);
      checked('int nc_def_var(int,str,int,int,void *,void *)',id[0],'values',4,1,dim,v);
      checked('int nc_enddef(int)',id[0]);
      checked('int nc_put_var_int(int,int,void *)',id[0],v[0],source);
    } finally { release('int nc_close(int)',id[0]); }
    checked('int nc_open(str,int,void *)',file,0,id);
    try {
      checked('int nc_inq_varid(int,str,void *)',id[0],'values',v);
      checked('int nc_get_var_int(int,int,void *)',id[0],v[0],dest);
    } finally { release('int nc_close(int)',id[0]); }
  }

  function parallel(file,source,dest) {
    if (source.length !== 2) throw Error('Use one integer per MPI rank (two in total)');
    const worker = fileURLToPath(new URL('./ranks.mjs',import.meta.url));
    const child = spawnSync('mpirun', ['--oversubscribe','-n','2',process.execPath,worker,file,...Array.from(source,String)],
                            {timeout:45000,encoding:'utf8',maxBuffer:1048576});
    if (child.error || child.status !== 0) throw Error('MPI-IO failed: '+(child.error || child.stderr));
    for (let i=0;i<2;++i) dest[i]=JSON.parse(readFileSync(file+'.'+i, 'utf8'));
  }

  function vector(format, values) {
    if (!Array.isArray(values) || !values.length || values.length>65536 ||
        values.some(n=>!Number.isInteger(n) || (n|0)!==n)) throw TypeError('Expected an int32 array');
    const encode = new Map([['hdf5',hdf5], ['mat',mat], ['netcdf',netcdf], ['pnetcdf',parallel]]).get(format);
    if (!encode) throw Error('Unknown scientific format');
    const folder = mkdtempSync(join(tmpdir(),'lmx-vector-'));
    try {
      const file=join(folder,'input.'+format);
      const out = new Int32Array(values.length);
      encode(file,Int32Array.from(values),out);
      return {bytes:readFileSync(file),values:[...out]};
    } finally { rmSync(folder,{recursive:true,force:true}); }
  }
  return {vector};
}
