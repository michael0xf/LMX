#!/bin/bash
# time_kernel.sh (haiku, for fifth, 23 December 2026): the translation of one kernel's sources by one translator, three rounds, each
# round in its own new folder. It is the step generations_wsl.sh runs as product 1 (generation 1 translates the kernel's sources):
#   the translator, the recipe, the sources folder, the program tool-program.lm2, the output folder — run in the output folder.
# Each round: GNU time user seconds, elapsed seconds, greatest resident memory in KiB, and the exit code. Needs a quiet machine.
# Usage: time_kernel.sh <kernel folder (lmx-dev/kernel-3 of the tree)> <translator binary (with its .lmx beside it)> <out folder> <out file>
set -u
K=$1
TOOL=$2
O=$3
OUT=$4
mkdir -p "$O"
: > "$OUT"
echo "# kernel $K; translator $TOOL; machine $(hostname); started $(date '+%H:%M:%S'); load $(cut -d' ' -f1 /proc/loadavg)" >> "$OUT"
for r in 1 2 3; do
    D=$O/round$r
    rm -rf "$D"
    mkdir -p "$D"
    ( cd "$D" && /usr/bin/time -f "%U %e %M" -o "$D/time.txt" timeout 900 "$TOOL" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$D" > "$D/tool.out" 2> "$D/tool.err" )
    rc=$?
    echo "round $r user_elapsed_maxrss $(tail -n 1 "$D/time.txt") rc $rc" >> "$OUT"
done
echo "# finished $(date '+%H:%M:%S'); load $(cut -d' ' -f1 /proc/loadavg)" >> "$OUT"
echo TIME-KERNEL-DONE >> "$OUT"
