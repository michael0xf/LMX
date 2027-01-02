#!/bin/sh
# End-to-end test in the same wasm32-wasi target as Commander.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../../.." && pwd)
tmp=$(mktemp -d "${TMPDIR:-/tmp}/lmx-network.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' HUP INT TERM
sh "$here/build.sh" "$tmp"
"${ZIG:-zig}" cc -target wasm32-wasi -fno-lto -O1 -g0 \
    -I"$root/docs/com.mtk.map/http/app" \
    -I"$root/third_party/lmx_c99_compact/vendor/dyad/src" \
    "$here/check/test.c" "$tmp/network/dyad.o" -lwasi-emulated-signal -o "$tmp/test.wasm"
if [ "$#" = 1 ]; then
    stage=$(cd "$1" && pwd)
else
    stage=
fi
node "$here/check/run.mjs" "$tmp/test.wasm" "$stage"
# Pass an existing POSIX stage to exercise the actual Commander local API.
if [ -n "$stage" ]; then
    "${ZIG:-zig}" cc -target wasm32-wasi -std=gnu11 -O1 -fno-lto -fno-sanitize=undefined \
        -mexception-handling -mllvm -wasm-enable-sjlj -mllvm -wasm-use-legacy-eh=true \
        -D_GNU_SOURCE -D_WASI_EMULATED_SIGNAL -D_WASI_EMULATED_GETPID -D_WASI_EMULATED_MMAN \
        -D_WASI_EMULATED_PROCESS_CLOCKS -I"$here/../include" -I"$here/../tty" \
        -I"$root/docs/com.mtk.map/lmx_commander/native" -include "$here/../include/host.h" \
        -include "$here/../posix/port.h" -include "$here/redirect.h" \
        "$here/check/unix.c" "$stage/posix/port.o" "$tmp/network/dyad.o" \
        -lwasi-emulated-signal -lwasi-emulated-getpid -o "$tmp/unix.wasm"
    node "$here/check/unix.mjs" "$tmp/unix.wasm" "$(cd "$tmp" && pwd)/local.sock"
fi
