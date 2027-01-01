#!/bin/sh
# From the repository root: ZIG=zig sh dev/k3-work/astra-web/wasm/tool/build.sh DIST
set -eu
[ "$#" = 1 ] || { echo 'Expected the Commander output directory' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../.." && pwd)
wasi=$root/dev/k3-work/cloud-opus-2/wasm
seed=$root/seed/linux
test -s "$1/wasi.mjs"
dest=$1/LMX-Tool
mkdir -p "$dest/sys"
cp "$here/README.md" "$here/lmx.mjs" "$here/compile.mjs" "$here/rebuild.mjs" "$wasi/system.c" "$wasi/tag.s" \
    "$seed/lmx.lmx" "$seed/lmx.build" "$dest/"
cp "$here/sys/wait.h" "$dest/sys/"
# Preserve Tool's stamp without including a second C copy of the kernel.
head -n 2 "$seed/lmx.c" > "$dest/lmx.header"
grep -q '^/\* text [0-9]' "$dest/lmx.header"
node "$dest/compile.mjs" "$seed" "$dest/lmx.wasm"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
node "$dest/rebuild.mjs" "$root/src" "$work/rebuilt"
for file in lmx.c lmx.lmx lmx.build; do
    cmp "$seed/$file" "$work/rebuilt/$file"
done
cmp "$dest/lmx.wasm" "$work/rebuilt/lmx.wasm"
echo 'PASS: WASI and Linux produced identical Tool files.'
