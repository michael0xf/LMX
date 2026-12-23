#!/bin/bash
# time_tools.sh (haiku, 23 December 2026, for opus): one kernel's sources translated by three tools in turn (A B C A B C A B C), the
# same step as generations_wsl.sh product 1 (the tool, the recipe, the sources folder, the program tool-program.lm2, the output folder,
# run in the output folder). Each run: GNU time user seconds, elapsed seconds, greatest resident memory in KiB, the exit code.
# Needs a quiet machine. Usage: time_tools.sh <kernel folder (lmx-dev/kernel-3)> <out folder> <out file> <tool A> <tool B> <tool C>
set -u
K=$1
O=$2
OUT=$3
TA=$4
TB=$5
TC=$6
mkdir -p "$O"
: > "$OUT"
echo "# kernel $K; A=$TA B=$TB C=$TC; machine $(hostname); started $(date '+%H:%M:%S'); load $(cut -d' ' -f1 /proc/loadavg)" >> "$OUT"
for r in 1 2 3; do
    for X in A B C; do
        case $X in A) T=$TA ;; B) T=$TB ;; C) T=$TC ;; esac
        D=$O/r$r$X
        rm -rf "$D"
        mkdir -p "$D"
        ( cd "$D" && /usr/bin/time -f "%U %e %M" -o "$D/time.txt" timeout 900 "$T" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$D" > "$D/tool.out" 2> "$D/tool.err" )
        rc=$?
        echo "round $r tool $X user_elapsed_maxrss $(tail -n 1 "$D/time.txt") rc $rc" >> "$OUT"
    done
done
echo "# finished $(date '+%H:%M:%S'); load $(cut -d' ' -f1 /proc/loadavg)" >> "$OUT"
echo TIME-TOOLS-DONE >> "$OUT"
