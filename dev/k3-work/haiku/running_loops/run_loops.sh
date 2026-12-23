#!/bin/bash
# run_loops.sh (haiku, 23 December 2026, for opus): the five loop programs of this folder through one product, each run ROUNDS times with
# user time by GNU time (the start program is the empty start the measure subtracts). Run in WSL, in a quiet window only.
# Usage: run_loops.sh <tree: the checkout whose lmx-dev/kernel-3 and tools/lmx_dev are measured> <product tool (its generation, lmx.lmx beside it)>
#                     <out folder, not there yet> [rounds, 5]
# The programs are prepared as `program: test`, so the running check applies to them (the texts copy of prepare_case.sh, with LMX_DEV_TOOLS
# of the tree for case_closure.py). Output: <out>/times.tsv (program, round, exit, user seconds, elapsed seconds, max RSS KB).
set -u
TREE=$1
TOOL=$2
OUT=$3
ROUNDS=${4:-5}
HERE=$(cd "$(dirname "$0")" && pwd)
PREP=${PREP:-$TREE/dev/k3-work/texts/tools/lmx_dev/prepare_case.sh}
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT" || exit 2
printf 'program\tround\texit\tuser_s\telapsed_s\tmax_rss_kb\n' > "$OUT/times.tsv"
for p in loop_start:LoopStart loop_empty:LoopEmpty loop_three_ops:LoopThreeOps loop_call:LoopCall loop_nested:LoopNested; do
    file=${p%%:*}
    grp=${p##*:}
    entry="$grp\\run"
    W=$OUT/$file
    mkdir -p "$W/src" "$W/product" || exit 2
    LMX_DEV_TOOLS=$TREE/tools/lmx_dev sh "$PREP" "$TREE/lmx-dev/kernel-3" "$W/src" "$HERE/$file.lm2" "$entry" > "$W/prepare.out" 2>&1 \
        || { echo "$file: not prepared (see $W/prepare.out)"; continue; }
    ( cd "$W/product" && timeout 1200 "$TOOL" "$W/src/recipe.lm2" "$W/src" "$W/src/program.lm2" "$W/product" > run.out 2> run.err ); c=$?
    [ "$c" = 0 ] && [ -f "$W/product/lmx.c" ] || { echo "$file: not translated, exit $c"; continue; }
    ( cd "$W/product" && $TCC -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o prog lmx.c "$AT" ) \
        || { echo "$file: not built"; continue; }
    cp "$W/product/lmx.lmx" "$W/product/prog.lmx" || { echo "$file: no text"; continue; }
    for r in $(seq 1 "$ROUNDS"); do
        ( cd "$W/product" && /usr/bin/time -f "%U %e %M" -o "time.$r" ./prog > "out.$r" 2>&1 ); code=$?
        read -r u e m < <(tail -n 1 "$W/product/time.$r")
        printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$file" "$r" "$code" "$u" "$e" "$m" >> "$OUT/times.tsv"
    done
done
echo "LOOPS-RUN-DONE $(date '+%H:%M:%S')"
