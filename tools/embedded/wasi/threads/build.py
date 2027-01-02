"""Compile C workers using shared wasm32 linear memory and Node worker_threads."""
from pathlib import Path
import runpy
import os, shutil, subprocess, sys, tempfile

HERE = Path(__file__).resolve().parent
V = HERE.parents[3] / "third_party/lmx_c99_compact/vendor"
CFLAGS = [os.environ.get("ZIG","zig"), "cc", "-target", "wasm32-wasi", "-std=gnu11",
          "-Oz", "-matomics", "-mbulk-memory", "-pthread", "-fno-lto", "-fno-stack-protector",
          "-I", V, "-I", V/"kann", "-D_WASI_EMULATED_SIGNAL", "-DHAVE_PTHREAD"]
NAMES = {"pthread_create":"create", "pthread_join":"join", "pthread_mutex_lock":"lock",
         "pthread_mutex_unlock":"unlock", "pthread_cond_wait":"wait", "pthread_cond_broadcast":"broadcast",
         **{name:name for name in ("malloc","calloc","realloc","free")}}


def build(root):
    out=root/"threads"
    out.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory() as d:
        work=Path(d)
        c=(V/"tinycthread/source/tinycthread.c").read_text()
        tiny=work/"tiny.c"
        tiny.write_text('#include "tinycthread/source/tinycthread.h"\n#include <stdlib.h>\n'+
                        c[c.index("/** Information to pass"):c.index("thrd_t thrd_current(")]+
                        c[c.index("int thrd_join("):c.index("int thrd_sleep(")])
        kann=(V/"kann/kann.c").read_text().replace("volatile int n_idle;", "_Atomic int n_idle;")
        threads=(V/"klib/kthread.c").read_text().replace("long i;\n} ktf_worker_t;", "_Atomic long i;\n} ktf_worker_t;")
        threads=threads.replace("__sync_fetch_and_add(&t->w[min_i].i, t->n_threads)",
                                "atomic_fetch_add(&t->w[min_i].i, t->n_threads)")
        threads=threads.replace("__sync_fetch_and_add(&w->i, w->t->n_threads)",
                                "atomic_fetch_add(&w->i, w->t->n_threads)")
        threads=threads.split("* kt_for with thread pool")[0].rsplit("/*",1)[0]
        (work/"kthread.c").write_text("#include <stdatomic.h>\n#include <stdint.h>\n#define alloca __builtin_alloca\n"+
                                       threads.replace("pthread_exit(0);","return 0;"))
        (work/"kann.c").write_text(kann.replace("pthread_exit(0);","return 0;"))
        header=(V/"cute_headers/cute_sync.h").read_text()
        pos=header.index("int cute_atomic_add(",header.index("#\terror Unsupported platform found"))
        end=header.index("void* cute_atomic_ptr_set(",pos)
        (work/"atomic.c").write_text('#include <stddef.h>\n#include "cute_headers/cute_sync.h"\n'+header[pos:end])
        objects=[]
        for src in (work/"kthread.c",work/"kann.c",V/"kann/kautodiff.c",tiny,work/"atomic.c",
                    HERE/"kernels.c",HERE/"runtime.c"):
            obj=work/(src.stem+".o")
            flags=[] if src.name=="runtime.c" else [f"-D{k}=pool_{v}" for k,v in NAMES.items()]
            subprocess.run([*CFLAGS,*flags,"-c",src,"-o",obj],check=True)
            objects.append(obj)
        # Keep the small WASI scheduler in its own member so a serial
        # program can link a subset of the thread code.
        archives=[]
        for name, members in {
            "liblmx_klib_threads.a": [0], "liblmx_kann.a": [1,2],
            "liblmx_sys_tinycthread.a": [3,6], "liblmx_cute_sync.a": [4]
        }.items():
            path=work/name
            subprocess.run([CFLAGS[0],"ar","rcs",path,*(objects[n] for n in members)],check=True)
            shutil.copyfile(path,root/name)
            archives.append(path)
        exports=["malloc","free","thread_square","thread_squares","batch_cost",
                 "stack_top","serve","stop_pool","__stack_pointer"]
        symbols = runpy.run_path(str(HERE.parent / "build.py"))["symbols"]
        for archive in archives:
            exports.extend(symbols(archive))
        exports = sorted(set(exports))
        subprocess.run([*CFLAGS,"-mexec-model=reactor","-Wl,--import-memory,--export-memory,--shared-memory",
                        "-Wl,--stack,2097152,--initial-memory=8388608,--max-memory=67108864",
                        *["-Wl,--export="+n for n in exports],objects[5],*archives,"-lm","-lwasi-emulated-signal",
                        "-o",out/"pool.wasm"],check=True)
    for src in HERE.glob("*.mjs"):
        shutil.copyfile(src,out/src.name)


if __name__=="__main__":
    build(Path(sys.argv[1]).resolve())
