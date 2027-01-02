"""Link an LMX Tool product twice, using the same five L2 methods and headers."""
from pathlib import Path
import os
import subprocess
import sys
import shutil

HERE = Path(__file__).resolve().parent
LIBS = ['liblmx_sqlite3.a','liblmx_sys_lz4.a','liblmx_arc_zstd.a','liblmx_sys_miniz.a']


def build(abi, work, tool):
    sample = abi/'check/l2'
    cc = [os.environ.get('ZIG','zig'),'cc','-target','wasm32-wasi','-O1','-fno-lto',
          '-D_GNU_SOURCE','-D_WASI_EMULATED_MMAN','-DSLJIT_CONFIG_AUTO=1','-DSLJIT_SINGLE_THREADED=1',
          '-DMINIZ_NO_ZLIB_APIS','-DMINIZ_NO_ZLIB_COMPATIBLE_NAMES',
          '-Wno-everything','-Werror=implicit-function-declaration',
          '-I',sample/'include','-I',tool,'-mexception-handling','-mllvm','-wasm-enable-sjlj',
          '-mllvm','-wasm-use-legacy-eh=true']
    thread = ['-D'+name+'=lmx_'+name for name in ('pthread_getattr_np','pthread_create','pthread_cond_timedwait')]
    program = work/'client.o'
    subprocess.run([*cc,*thread,'-c',work/'l2/lmx.c','-o',program],check=True)
    for mode, inputs in [('static',[abi/lib for lib in LIBS]), ('dynamic',[HERE/'imports.c'])]:
        subprocess.run([*cc,*thread,program,tool/'system.c',tool/'tag.s',*inputs,
                        '-Wl,-s,--stack,8388608,--export-table,--export=__stack_pointer',
                        '-lwasi-emulated-mman','-lwasi-emulated-signal','-lwasi-emulated-process-clocks',
                        '-o',sample/(mode+'.wasm')],check=True)
    for name in ('imports.c','check.mjs'):
        shutil.copyfile(HERE/name,sample/name)


if __name__=='__main__':
    build(*[Path(p).resolve() for p in sys.argv[1:]])
