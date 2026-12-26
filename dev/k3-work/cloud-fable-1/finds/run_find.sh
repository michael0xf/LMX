#!/bin/sh
# run_find.sh <program.lm2> [<out folder>] : one find program of this folder is translated by the kernel's tool (the short way: a recipe
# with `program: test`), built by the pinned TinyCC (CC=gcc builds it by gcc -O1 instead) and run; what it prints is printed.
# TOOL is the kernel's tool (default /home/mtk/k3-tool/lmx). Exit: the program's own; 3 the tool refused (its words are printed); 4 the C is not built.
set -u
FILE=${1:?usage: run_find.sh <program.lm2> [<out folder>]}
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$HERE/../../../.." && pwd)
OUT=${2:-$REPO/build/cloud-fable-1/find-$(basename "$FILE" .lm2)}
TOOL=${TOOL:-/home/mtk/k3-tool/lmx}
R=${LMX_TCC_ROOT:-/home/mtk/.local/opt/lmx-tcc-jammy/root}
ATOMIC=${ATOMIC:-/usr/lib/x86_64-linux-gnu/libatomic.so.1}
FILE=$(cd "$(dirname "$FILE")" && pwd)/$(basename "$FILE")
rm -rf "$OUT"; mkdir -p "$OUT/sources/test" "$OUT/product" || exit 2
printf 'recipe:\n    program: test\n    product: "lmx.c"\n    checks:\n' > "$OUT/sources/recipe.lm2"
cp "$FILE" "$OUT/sources/program.lm2"
( cd "$OUT" && "$TOOL" "$OUT/sources/recipe.lm2" "$OUT/sources" "$OUT/sources/program.lm2" "$OUT/product" > tool.out 2>&1 ) || { grep -v '^tool: text' "$OUT/tool.out" | head -n 6; exit 3; }
. "$REPO/tools/lmx_dev/target_row.sh"
lmx_target "$OUT/product/lmx.build" "$ATOMIC"
if [ "${CC:-tcc}" = gcc ]; then gcc -O1 -w $CFLAGS -o "$OUT/product/lmx" "$OUT/product/lmx.c" $LIBS > "$OUT/cc.out" 2>&1
else "$R/usr/bin/tcc" "-B$R/usr/lib/x86_64-linux-gnu/tcc" $CFLAGS -o "$OUT/product/lmx" "$OUT/product/lmx.c" $LIBS > "$OUT/cc.out" 2>&1; fi || { grep -m 3 'error' "$OUT/cc.out"; exit 4; }
cd "$OUT/product" && timeout 60 ./lmx
