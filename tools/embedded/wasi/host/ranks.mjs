// Launched by the scientific backend under the Open MPI launcher. The
// communicator and MPI_INFO_NULL are Open MPI handles, never guest pointers.
import koffi from 'koffi';
import {writeFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';

const [file,...inputs]=process.argv.slice(2);
if (inputs.length!==2 || process.env.OMPI_COMM_WORLD_SIZE!=='2') throw Error('Expected two ranks');
const mpi=koffi.load('libmpi.so.40',{global:true});
const lib=koffi.load(fileURLToPath(new URL('./liblmx_science.so',import.meta.url)),{deep:true});
const world=mpi.symbol('ompi_mpi_comm_world','char'), info=mpi.symbol('ompi_mpi_info_null','char');
function check(sig,...args) {
  const rc=(sig.includes('MPI_')?mpi:lib).func(sig)(...args);
  if (rc!==0) throw Error(sig+' failed: '+rc);
}
check('int MPI_Init(void *,void *)',null,null);
try {
  const rank=new Int32Array(1),id=new Int32Array(1),dim=new Int32Array(1),v=new Int32Array(1);
  check('int MPI_Comm_rank(void *,void *)',world,rank);
  const offset=new BigInt64Array([BigInt(rank[0])]), n=new BigInt64Array([1n]);
  check('int ncmpi_create(void *,str,int,void *,void *)',world,file,4,info,id);
  check('int ncmpi_def_dim(int,str,int64_t,void *)',id[0],'rank',2,dim);
  check('int ncmpi_def_var(int,str,int,int,void *,void *)',id[0],'value',4,1,dim,v);
  check('int ncmpi_enddef(int)',id[0]);
  const values=Int32Array.of(Number(inputs[rank[0]]));
  check('int ncmpi_put_vara_int_all(int,int,void *,void *,void *)',id[0],v[0],offset,n,values);
  check('int ncmpi_close(int)',id[0]);
  check('int ncmpi_open(void *,str,int,void *,void *)',world,file,0,info,id);
  check('int ncmpi_inq_varid(int,str,void *)',id[0],'value',v);
  const out=new Int32Array(1);
  check('int ncmpi_get_vara_int_all(int,int,void *,void *,void *)',id[0],v[0],offset,n,out);
  check('int ncmpi_close(int)',id[0]);
  writeFileSync(file+'.'+rank[0],JSON.stringify(out[0]),{flag:'wx'});
} finally { check('int MPI_Finalize()'); }
