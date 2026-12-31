#!/bin/sh
# Compile the shared Commander panel graph once for both Node front ends.
set -eu
[ "$#" = 2 ] || { echo 'usage: ZIG=zig sh build.sh HOST_TOOL OUT_DIR' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
wasi=$root/dev/k3-work/cloud-opus-2/wasm
mkdir -p "$2"
out=$(cd "$2" && pwd)
tmp=$(mktemp -d "$out/.wasm.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP
tool=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
sh "$here/../x86/panels/generate.sh" "$tool" "$tmp"
# generate.sh emits switches for NT and DOS only. Use the seed's default row.
cp "$root/seed/linux/lmx.build" "$tmp/lmx.build"
vendor="$root/third_party/lmx_c99_compact/vendor"
gui="$root/docs/com.mtk.map/lmx_commander/native/gui"
sh "$here/assets.sh" "$tmp" "$out" "$vendor" "$gui"
cd "$here"
ZIG=${ZIG:-zig} \
    OPT="${OPT:--O1} -I. -I$tmp -I$vendor -I$vendor/stb -I$gui screen.c $gui/font_stb.c -D_WASI_EMULATED_MMAN" sh "$wasi/build.sh" "$tmp" "$tmp/lmx.wasm"
cp "$tmp/lmx.wasm" "$tmp/lmx.lmx" "$wasi/wasi.mjs" "$here/device.mjs" \
    "$here/commander.mjs" "$here/screen.mjs" "$here/x11.mjs" "$here/window.py" "$here/README.md" "$root/LICENSE" "$out/"
bash "$root/tools/embedded/preview-abi.sh" "$tool" "$out"
