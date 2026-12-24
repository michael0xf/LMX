#!/bin/bash
# fp_diag_build.sh (haiku, 23 December 2026): the float_printer test of be50a6b6c with a line per loop step on stderr (unbuffered), translated by the be50
# tree's generation-3 tool, built for win32 (pinned TinyCC, cross from WSL). Usage: fp_diag_build.sh <test file, a WSL path> <out folder, not there yet>
set -u
TEST=$1
OUT=$2
TREE=/tmp/k3-haiku-be50/tree
TOOL=/tmp/k3-coder-fast-haiku-be50/generations/b/3/lmx
WTCC=/home/mtk/.local/opt/lmx-tcc-win32
[ -e "$OUT" ] && { echo "exists: $OUT"; exit 2; }
mkdir -p "$OUT/src" "$OUT/product" || exit 2
LMX_DEV_TOOLS=$TREE/tools/lmx_dev sh "$TREE/tools/lmx_dev/prepare_case.sh" "$TREE/lmx-dev/kernel-3" "$OUT/src" "$TEST" 'FloatPrinterCheck\all\run' > "$OUT/prepare.out" 2>&1 || { echo "prepare failed"; head -n 2 "$OUT/prepare.out"; exit 2; }
( cd "$OUT/product" && timeout 1200 "$TOOL" "$OUT/src/recipe.lm2" "$OUT/src" "$OUT/src/program.lm2" "$OUT/product" > run.out 2> run.err ); c=$?
echo "translate exit $c"
[ "$c" = 0 ] && [ -f "$OUT/product/lmx.c" ] || { echo "no C"; exit 2; }
( cd "$WTCC" && ./x86_64-win32-tcc -B rt -I include-tcc -I rt/include -I rt/include/winapi -L rt -L rt/lib -o "$OUT/product/lmx.exe" "$OUT/product/lmx.c" ) > "$OUT/wbuild.out" 2>&1; w=$?
echo "win32 build exit $w"
echo "FP-BUILD-END"
