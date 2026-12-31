#!/bin/sh
# Compile the translated compact loader for wasm32-wasi.
set -eu
root=/mnt/c/Nyasha_Planet/LMX
ports=$root/dev/k3-work/grok/ports
zig=/home/mtk/.local/opt/zig-0.17.1/zig
stage=${COMPACT_STAGE:-/tmp/lmx-ports/compact-stage}
out=/tmp/lmx-ports/compact-wasm
vendor=$root/third_party/lmx_c99_compact/vendor
lib=$root/lmx-dev/libraries
[ -s "$stage/embedded.c" ] || { echo "translate the compact loader first" >&2; exit 2; }
rm -rf "$out"
mkdir -p "$out/obj"
# Reuse the Linux https archive only if it was built for wasm; otherwise compile curl for wasi.
CC="$zig cc -target wasm32-wasi" TARGET=linux LMX_CHAT=0 sh "$lib/install/https/build.sh" "$out/https" || {
    echo "https wasi build failed"
    exit 2
}
echo "https built"
