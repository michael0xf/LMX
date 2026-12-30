#!/bin/sh
# Translate the panel program once, then build the three independent pairs.
set -eu
[ "$#" = 2 ] || { echo 'usage: build.sh HOST_TOOL OUT_DIR' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$2"
out=$(cd "$2" && pwd)
ulimit -s 65536
sh "$here/panels/generate.sh" "$1" "$out/product"
grep -Fq '(arena->platforms) = 56;' "$out/product/lmx.c" ||
    { echo 'Rebuild the host Tool with core.sh first' >&2; exit 1; }
sh "$here/nt/build.sh" "$out/product/lmx.c" "$out/nt32"
sh "$here/dos/build.sh" "$out/product" "$out/dos"
for dest in nt32 dos/terminal dos/graphics; do
    cmp "$out/product/lmx.lmx" "$out/$dest/lmx.lmx"
    test -s "$out/$dest/lmx.exe"
    echo "$out/$dest OK"
done
