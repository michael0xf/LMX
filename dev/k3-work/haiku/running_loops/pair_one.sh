#!/bin/bash
# pair_one.sh (haiku, 23 December 2026, for opus's window): ONE program prepared twice from the same sources and translated by the same tool:
# with the running check (the recipe as prepare_case.sh writes it: components: kernel, program: test) and without it (one line
# `components: kernel test`, no program:). The two variants alternate round by round, each run with GNU time (user, elapsed, max RSS).
# Usage: pair_one.sh <tree: lmx-dev/kernel-3 and tools/lmx_dev of the product> <tool: the generation-3 binary, lmx.lmx beside it>
#                    <out folder, not there yet> <program .lm2> <entry, e.g. LoopTenOps\run> [rounds, 3]
set -u
TREE=$1
TOOL=$2
OUT=$3
FILE=$4
ENTRY=$5
ROUNDS=${6:-3}
PREP=$TREE/tools/lmx_dev/prepare_case.sh
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT/check/src" "$OUT/nocheck/src" || exit 2
echo "before: load $(cut -d' ' -f1 /proc/loadavg) free $(free -m | awk 'NR==2{print $7}') MiB lmx $(pgrep -c -x lmx)"
LMX_DEV_TOOLS=$TREE/tools/lmx_dev sh "$PREP" "$TREE/lmx-dev/kernel-3" "$OUT/check/src" "$FILE" "$ENTRY" > "$OUT/prepare.out" 2>&1 || { echo "not prepared: $(head -n 2 "$OUT/prepare.out")"; exit 2; }
cp -r "$OUT/check/src/." "$OUT/nocheck/src/" || exit 2
awk '/program:/ {next} /components:/ {sub(/components:.*/, "components: kernel test"); print; next} {print}' "$OUT/check/src/recipe.lm2" > "$OUT/nocheck/src/recipe.lm2"
echo "recipe with the check:"; cat "$OUT/check/src/recipe.lm2"; echo "recipe without the check:"; cat "$OUT/nocheck/src/recipe.lm2"
for v in check nocheck; do
    mkdir -p "$OUT/$v/product"
    ( cd "$OUT/$v/product" && timeout 1200 "$TOOL" "$OUT/$v/src/recipe.lm2" "$OUT/$v/src" "$OUT/$v/src/program.lm2" "$OUT/$v/product" > run.out 2> run.err ); c=$?
    echo "$v: translate exit $c, lmx.c $(test -f "$OUT/$v/product/lmx.c" && echo yes || echo no), its C has lm_work: $(grep -c lm_work "$OUT/$v/product/lmx.c" 2>/dev/null)"
    [ "$c" = 0 ] && [ -f "$OUT/$v/product/lmx.c" ] || { tail -n 3 "$OUT/$v/product/run.out" | cut -c1-200; exit 2; }
    ( cd "$OUT/$v/product" && $TCC -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o prog lmx.c "$AT" ) || { echo "$v: not built"; exit 2; }
    cp "$OUT/$v/product/lmx.lmx" "$OUT/$v/product/prog.lmx" || { echo "$v: no text beside prog"; exit 2; }
done
for r in $(seq 1 "$ROUNDS"); do
    for v in check nocheck; do
        ( cd "$OUT/$v/product" && /usr/bin/time -f "%U %e %M" -o "time.$r" ./prog > "out.$r" 2>&1 ); code=$?
        echo "round $r $v exit $code user_elapsed_maxrss $(tail -n 1 "$OUT/$v/product/time.$r")"
    done
done
echo "after: load $(cut -d' ' -f1 /proc/loadavg) free $(free -m | awk 'NR==2{print $7}') MiB lmx $(pgrep -c -x lmx)"
echo "PAIR-END $(date '+%H:%M:%S')"
