#!/bin/sh
set -eu
[ "$#" = 3 ] || { echo 'Usage: sh link.sh WASI_STAGE ABI_FULL terminal|window' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../.." && pwd)
d=$root/dev/k3-work/cloud-opus-2/wasm
stage=$(cd "$1" && pwd)
abi=$(cd "$2" && pwd)
case "$3" in
    terminal) view=terminal; set -- ;;
    window) view=window; set -- "$stage"/gui/*.o ;;
    *) exit 2 ;;
esac
base=$stage/$view/product
set -- "$@" "$stage"/media/pdfio/*.o "$stage"/services/*.o "$stage"/db/*.o "$stage"/network/*.o "$stage"/posix/*.o
"${ZIG:-zig}" cc -target wasm32-wasi -mexception-handling -mllvm -wasm-enable-sjlj \
    -mllvm -wasm-use-legacy-eh=true -O1 -fno-lto -fno-sanitize=undefined \
    -Dpthread_create=lmx_pthread_create -Dpthread_getattr_np=lmx_pthread_getattr_np \
    -Dpthread_cond_timedwait=lmx_pthread_cond_timedwait -Wno-unused-command-line-argument \
    -o "$base/commander.wasm" "$base/commander.o" "$stage/$view"/media/*.o "$@" \
    "$root/tools/embedded/wasi/system.c" "$d/system.c" "$d/tag.s" "$abi"/*.a \
    -lwasi-emulated-signal -lwasi-emulated-mman -lwasi-emulated-getpid \
    -lwasi-emulated-process-clocks -Wl,--stack,8388608 -Wl,--export-table \
    -Wl,--export=__stack_pointer ${STRIP--Wl,-s}
