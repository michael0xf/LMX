#!/bin/sh
# The C of a product (the tool's own or a program's) into a WebAssembly module without threads.
#   sh build.sh <the folder of lmx.c> <the module to write> [legacy | new]
# The compiler is $ZIG (zig 0.17.1 from PyPI, `pip download ziglang`: clang 22 and wasi-libc in one file). The switches are the row `default:` of lmx.build, the
# one the seed holds where the product has none, without -pthread: this module has one thread. What the target adds:
#   -mexception-handling, -wasm-enable-sjlj   setjmp and longjmp are made of the exceptions of WebAssembly;
#   legacy | new                              the form of those exceptions: `legacy` is what browsers and Node 22 take, `new` (exnref) what wasmtime takes;
#   tag.s                                     the tag of longjmp, which the libc of zig does not define;
#   system.c                                  three answers of the system that this libc gives so that the kernel cannot go by them;
#   -Dpthread_…=lmx_pthread_…                 the calls of these three go there (the libc of zig does not let a program define them itself);
#   --stack 8388608                           the stack of the first Thread, as on Linux, macOS and Windows.
#   --export-table, --export=__stack_pointer  what a host needs to go on from a kept copy of the memory (../run/runner.lm2, `ready`).
# OPT: the level of optimisation (-O1). No line of the C is changed for this target.
set -eu
here=$(cd "$(dirname "$0")" && pwd); root=$(cd "$here/../../../.." && pwd)
from=$1; out=$2; form=${3:-legacy}
row=$from/lmx.build; [ -f "$row" ] || row=$root/seed/linux/lmx.build
switches=$(sed -n 's/^default\.switches=//p' "$row" | tr -d '\r' | sed 's/-pthread//')
case $form in legacy) old=true ;; new) old=false ;; *) echo "legacy or new: $form" >&2; exit 2 ;; esac
ours=
for name in pthread_getattr_np pthread_create pthread_cond_timedwait; do ours="$ours -D$name=lmx_$name"; done
# shellcheck disable=SC2086
"$ZIG" cc -target wasm32-wasi ${OPT:--O1} $switches $ours -Wno-everything -Werror=implicit-function-declaration -mexception-handling \
    -mllvm -wasm-enable-sjlj -mllvm -wasm-use-legacy-eh=$old "$from/lmx.c" "$here/system.c" "$here/tag.s" -o "$out" -Wl,--stack,8388608 -Wl,--export-table -Wl,--export=__stack_pointer ${STRIP--Wl,-s}
