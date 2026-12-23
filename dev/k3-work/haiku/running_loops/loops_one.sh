#!/bin/bash
# loops_one.sh (haiku, 23 December 2026, for opus): ONE loop program prepared as program: test (as run_loops.sh does), translated by one product
# tool, built with the Linux flags and run ROUNDS times with GNU time. For the quick check of the order of magnitude of a loop.
# Usage: loops_one.sh <tree: lmx-dev/kernel-3 and tools/lmx_dev of the product> <product tool (its generation, lmx.lmx beside it)>
#                      <out folder, not there yet> <program .lm2> <entry, e.g. LoopEmpty\run> [rounds, 3]
set -u
TREE=$1
TOOL=$2
OUT=$3
FILE=$4
ENTRY=$5
ROUNDS=${6:-3}
PREP=${PREP:-/mnt/c/Nyasha_Planet/LMX/dev/k3-work/texts/tools/lmx_dev/prepare_case.sh}
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT/src" "$OUT/product" || exit 2
LMX_DEV_TOOLS=$TREE/tools/lmx_dev sh "$PREP" "$TREE/lmx-dev/kernel-3" "$OUT/src" "$FILE" "$ENTRY" > "$OUT/prepare.out" 2>&1 || { echo "not prepared"; exit 2; }
( cd "$OUT/product" && timeout 1200 "$TOOL" "$OUT/src/recipe.lm2" "$OUT/src" "$OUT/src/program.lm2" "$OUT/product" > run.out 2> run.err ); c=$?
echo "translate exit $c, lmx.c $(test -f "$OUT/product/lmx.c" && echo yes || echo no)"
[ "$c" = 0 ] && [ -f "$OUT/product/lmx.c" ] || { tail -n 4 "$OUT/product/run.out" | cut -c1-200; exit 2; }
( cd "$OUT/product" && $TCC -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o prog lmx.c "$AT" ) || { echo "not built"; exit 2; }
cp "$OUT/product/lmx.lmx" "$OUT/product/prog.lmx"
for r in $(seq 1 "$ROUNDS"); do
    ( cd "$OUT/product" && /usr/bin/time -f "%U %e %M" -o "time.$r" ./prog > "out.$r" 2>&1 ); code=$?
    echo "round $r exit $code user_elapsed_maxrss $(tail -n 1 "$OUT/product/time.$r")"
done
echo "LOOPONE-END $(date '+%H:%M:%S')"
