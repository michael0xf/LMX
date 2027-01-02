#!/bin/sh
# Translate the same full application twice, using the native and WASI Tools.
set -eu
[ "$#" = 3 ] || { echo "usage: sh translate.sh HOST_TOOL WASI_TOOL_DIR NEW_OUTPUT" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../.." && pwd)
common=$root/docs/com.mtk.map/lmx_commander/native
tool=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
wasi=$(cd "$2" && pwd)
test -x "$tool"
test -s "$wasi/lmx.wasm"
test -s "$wasi/lmx.mjs"
mkdir "$3"
out=$(cd "$3" && pwd)
ulimit -s 65536
unset TARGET NC_MIRROR_RUNTIME LMX_TEST_AUDIO
export LMX_START=full
# Use the POSIX source selection for the reference build.
export TARGET=linux
case $(uname -s) in
    Linux) ;;
    *) echo 'Use the Linux host Tool to prepare the POSIX reference.' >&2; exit 2 ;;
esac
for view in terminal window; do
    if [ "$view" = window ]; then NC_SDL=1; else NC_SDL=0; fi
    export NC_SDL
    host=$out/native/$view
    guest=$out/wasi/$view
    sh "$common/build.sh" --translate-only "$tool" "$host"
    mkdir -p "$guest"
    cp -R "$host/src" "$guest/src"
    cp "$host"/*.h "$guest/"
    if [ "$view" = window ]; then test -s "$guest/math_examples.h"; fi
    node "$wasi/lmx.mjs" "$guest/src/recipe.lm2" "$guest/src" "$guest/src/program.lm2" "$guest/product"
    for f in lmx.lmx lmx.c lmx.rows; do test -s "$guest/product/$f"; done
    cmp "$host/product/lmx.lmx" "$guest/product/lmx.lmx"
done
python3 -B "$here/parity/check.py" compare "$out/native" "$out/wasi" > "$out/graphs.json"
echo 'Both full Commander graphs match. See graphs.json for the menu and command inventories.'
