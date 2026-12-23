#!/bin/bash
# repeat_tools.sh (haiku, 23 December 2026, for opus): the disturbed runs of time_tools.sh, repeated in a quiet machine. Coder's generations
# ran beside the comparison from 17:12:45 (opus): round 2 tool C (it was running then, 17:12:18-17:12:52) and round 3 tools A, B, C.
# The same step, the same tools, the same kernel as time_tools.sh. Usage: repeat_tools.sh <kernel folder> <out folder> <out file> <tool A> <tool B> <tool C>
set -u
K=$1
O=$2
OUT=$3
TA=$4
TB=$5
TC=$6
mkdir -p "$O"
: > "$OUT"
echo "# repeat of the disturbed runs (round 2 tool C; round 3 tools A B C) of time_tools.sh; kernel $K; machine $(hostname); started $(date '+%H:%M:%S'); load $(cut -d' ' -f1 /proc/loadavg)" >> "$OUT"
for item in "2 C" "3 A" "3 B" "3 C"; do
    read r X <<< "$item"
    case $X in A) T=$TA ;; B) T=$TB ;; C) T=$TC ;; esac
    D=$O/r${r}${X}
    rm -rf "$D"
    mkdir -p "$D"
    ( cd "$D" && /usr/bin/time -f "%U %e %M" -o "$D/time.txt" timeout 900 "$T" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$D" > "$D/tool.out" 2> "$D/tool.err" )
    rc=$?
    echo "repeat round $r tool $X user_elapsed_maxrss $(tail -n 1 "$D/time.txt") rc $rc" >> "$OUT"
done
echo "# finished $(date '+%H:%M:%S'); load $(cut -d' ' -f1 /proc/loadavg)" >> "$OUT"
echo REPEAT-TOOLS-DONE >> "$OUT"
