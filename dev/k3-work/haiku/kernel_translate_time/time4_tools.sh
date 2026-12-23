#!/bin/bash
# time4_tools.sh (haiku, 23 December 2026, for opus): one kernel's sources translated by four tools in turn (rounds of j153, j154, j155, j156),
# the same step as generations_wsl.sh product 1 (the tool, the recipe, the sources folder, the program tool-program.lm2, the output folder,
# run in the output folder). Each run: GNU time user seconds, elapsed seconds, greatest resident memory in KiB, the exit code.
# Needs a quiet machine. Usage: time4_tools.sh <kernel folder (lmx-dev/kernel-3)> <out folder, not there yet> <out file>
set -u
K=$1
O=$2
OUT=$3
TOOLS="j153=/tmp/k3-coder-fast-j153/generations/b/3/lmx j154=/tmp/k3-coder-fast-j154/generations/b/3/lmx j155=/tmp/k3-coder-fast-j155/generations/b/3/lmx j156=/tmp/k3-coder-fast-j156/generations/b/3/lmx"
mkdir -p "$O" || exit 2
: > "$OUT"
echo "# kernel $K; tools: $TOOLS; machine $(hostname); started $(date '+%H:%M:%S'); load $(cut -d' ' -f1 /proc/loadavg)" >> "$OUT"
for r in 1 2 3; do
    for pair in $TOOLS; do
        X=${pair%%=*}
        T=${pair#*=}
        if [ ! -x "$T" ]; then echo "round $r tool $X missing $T" >> "$OUT"; continue; fi
        D=$O/r$r$X
        mkdir -p "$D"
        ( cd "$D" && /usr/bin/time -f "%U %e %M" -o "$D/time.txt" timeout 900 "$T" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$D" > "$D/tool.out" 2> "$D/tool.err" )
        rc=$?
        echo "round $r tool $X user_elapsed_maxrss $(tail -n 1 "$D/time.txt" 2>/dev/null) rc $rc load $(cut -d' ' -f1 /proc/loadavg)" >> "$OUT"
    done
done
echo "# finished $(date '+%H:%M:%S'); load $(cut -d' ' -f1 /proc/loadavg)" >> "$OUT"
echo TIME4-DONE
