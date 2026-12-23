#!/bin/bash
# time_arr2.sh (haiku, 23 December 2026): the user time of the twelve programs of this folder (fable_pc's design: the assignment in a loop
# inside each program; arr2_start: no loop; arr2_empty_loop: the loop alone), five rounds, the programs of each round in turn (interleaved).
# Needs a quiet machine. Each run: GNU time user seconds, elapsed seconds, exit code (the program's return: 1 for the assignment, 0 for the baselines).
# Usage: time_arr2.sh <build folder of run_entry.sh (the arr2 programs)> <out file (a Windows or WSL path)>
set -u
B=$1
OUT=$2
PROGS="arr2_001_nocheck arr2_001_check arr2_002_nocheck arr2_002_check arr2_004_nocheck arr2_004_check arr2_016_nocheck arr2_016_check arr2_256_nocheck arr2_256_check arr2_empty_loop arr2_start"
TMP=$(mktemp)
: > "$OUT"
echo "# build folder $B; machine $(hostname); started $(date '+%H:%M:%S'); load $(cut -d' ' -f1 /proc/loadavg)" >> "$OUT"
for r in 1 2 3 4 5; do
    for f in $PROGS; do
        P=$B/$f/src/product/$f
        /usr/bin/time -f "%U %e" -o "$TMP" "$P" > /dev/null 2> /dev/null
        rc=$?
        echo "round $r $f user_elapsed $(tail -n 1 "$TMP") rc $rc" >> "$OUT"
    done
done
echo "# finished $(date '+%H:%M:%S'); load $(cut -d' ' -f1 /proc/loadavg)" >> "$OUT"
echo TIME-ARR2-DONE >> "$OUT"
rm -f "$TMP"
