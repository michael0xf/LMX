#!/bin/sh
set -eu
here=$(cd "$(dirname "$0")" && pwd)
out=$1/posix
mkdir -p "$out"
"${ZIG:-zig}" cc -target wasm32-wasi -std=gnu11 -O1 -fno-lto -fno-sanitize=undefined \
  -mexception-handling -mllvm -wasm-enable-sjlj -mllvm -wasm-use-legacy-eh=true \
  -D_GNU_SOURCE -D_WASI_EMULATED_SIGNAL -D_WASI_EMULATED_GETPID -D_WASI_EMULATED_MMAN \
  -D_WASI_EMULATED_PROCESS_CLOCKS -I"$here/../include" -I"$here/../tty" \
  -c "$here/port.c" -o "$out/port.o"
