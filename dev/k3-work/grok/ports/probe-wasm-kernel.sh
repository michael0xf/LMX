#!/bin/sh
# Compile the current seed for wasm32-wasi with POSIX refusal stubs.
set -eu
root=/mnt/c/Nyasha_Planet/LMX
ports=$root/dev/k3-work/grok/ports
zig=/home/mtk/.local/opt/zig-0.17.1/zig
node=/home/mtk/.local/opt/lmx-pages-node/node-v20.19.6-linux-x64/bin/node
seed=$root/seed/linux
work=/tmp/lmx-ports/wasm
mkdir -p "$work/out"
row=$seed/lmx.build
switches=$(sed -n 's/^default\.switches=//p' "$row" | tr -d '\r' | sed 's/-pthread//')
# shellcheck disable=SC2086
"$zig" cc -target wasm32-wasi -O1 $switches \
    -include "$ports/wasi_compat.h" \
    -D_WASI_EMULATED_MMAN -D_WASI_EMULATED_SIGNAL -D_WASI_EMULATED_PROCESS_CLOCKS \
    -Dpthread_getattr_np=lmx_pthread_getattr_np -Dpthread_create=lmx_pthread_create \
    -Dpthread_cond_timedwait=lmx_pthread_cond_timedwait \
    -Wno-everything -Werror=implicit-function-declaration \
    -mexception-handling -mllvm -wasm-enable-sjlj -mllvm -wasm-use-legacy-eh=true \
    "$seed/lmx.c" "$root/dev/k3-work/cloud-opus-2/wasm/system.c" \
    "$ports/wasi_stubs.c" "$root/dev/k3-work/cloud-opus-2/wasm/tag.s" \
    -o "$work/lmx.wasm" -lwasi-emulated-mman -lwasi-emulated-signal \
    -lwasi-emulated-process-clocks -Wl,--stack,8388608
ls -l "$work/lmx.wasm"
set +e
"$node" "$root/dev/k3-work/cloud-opus-2/wasm/node.mjs" \
    "$work/lmx.wasm" "$seed/lmx.lmx" "$work/out" --
status=$?
set -e
echo "wasm run exit $status"
# The tool answers 2 when the start words are missing. That is the host reply.
[ "$status" = 2 ]
