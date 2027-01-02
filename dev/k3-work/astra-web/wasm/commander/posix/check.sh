#!/bin/sh
set -eu
here=$(cd "$(dirname "$0")" && pwd)
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
sh "$here/build.sh" "$out"
"${ZIG:-zig}" cc -target wasm32-wasi -Wno-unused-command-line-argument -std=gnu11 -O0 -fno-lto -fno-sanitize=undefined \
  -mexception-handling -mllvm -wasm-enable-sjlj -mllvm -wasm-use-legacy-eh=true \
  -D_GNU_SOURCE -D_WASI_EMULATED_SIGNAL -D_WASI_EMULATED_GETPID -D_WASI_EMULATED_MMAN \
  -D_WASI_EMULATED_PROCESS_CLOCKS -I"$here/../include" -I"$here/../tty" \
  "$here/check.c" "$out/posix/port.o" "$here/../../../../cloud-opus-2/wasm/tag.s" \
  -lwasi-emulated-signal -lwasi-emulated-getpid -o "$out/check.wasm"
cd "$out"
TZ=America/New_York node --no-addons --no-warnings "$here/check.mjs" "$out/check.wasm"
