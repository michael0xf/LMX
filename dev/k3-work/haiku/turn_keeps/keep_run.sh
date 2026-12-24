#!/bin/bash
# keep_run.sh (haiku, 23 December 2026, for fifth's two root cases): one program prepared with the tree's own prepare_case.sh, translated by the
# tree's generation-3 tool, built with the Linux flags, and run once. Prints the translator's first lines (a refusal's words, or the walk line),
# the exit of the translation and of the program, and the program's output. Use it through the room: bash tools/lmx_dev/room_wsl.sh bash <this>.
# Usage: keep_run.sh <tree: lmx-dev/kernel-3 and tools/lmx_dev> <tool: the generation-3 binary, lmx.lmx beside it> <out folder, not there yet>
#                    <program .lm2> <entry, e.g. KeepCount\run>
set -u
TREE=$1
TOOL=$2
OUT=$3
FILE=$4
ENTRY=$5
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT/src" "$OUT/product" || exit 2
LMX_DEV_TOOLS=$TREE/tools/lmx_dev sh "$TREE/tools/lmx_dev/prepare_case.sh" "$TREE/lmx-dev/kernel-3" "$OUT/src" "$FILE" "$ENTRY" > "$OUT/prepare.out" 2>&1 || { echo "not prepared: $(head -n 3 "$OUT/prepare.out" | cut -c1-200)"; exit 2; }
( cd "$OUT/product" && timeout 1200 "$TOOL" "$OUT/src/recipe.lm2" "$OUT/src" "$OUT/src/program.lm2" "$OUT/product" > run.out 2> run.err ); c=$?
echo "translate exit $c, lmx.c $(test -f "$OUT/product/lmx.c" && echo yes || echo no)"
grep -v '^[[:space:]]*$' "$OUT/product/run.out" "$OUT/product/run.err" 2>/dev/null | head -n 4 | cut -c1-200
[ "$c" = 0 ] && [ -f "$OUT/product/lmx.c" ] || { echo "no program"; exit 2; }
( cd "$OUT/product" && $TCC -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o prog lmx.c "$AT" ) || { echo "not built"; exit 2; }
cp "$OUT/product/lmx.lmx" "$OUT/product/prog.lmx"
( cd "$OUT/product" && timeout 60 ./prog > out.txt 2> err.txt ); p=$?
echo "program exit $p; output: $(grep -v '^[[:space:]]*$' "$OUT/product/out.txt" | head -n 3 | tr '\n' '|' | cut -c1-200)"
echo "KEEP-END $(basename "$FILE") $p"
