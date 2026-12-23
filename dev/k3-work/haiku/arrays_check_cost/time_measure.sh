#!/bin/bash
# time_measure.sh (haiku, 23 December 2026): the user time of the ten measurement programs of build_measure.sh, five rounds, each
# round running the ten programs in turn (interleaved, so a drift of the machine hits every program alike). Needs a quiet machine:
# nothing else runs in WSL while it runs. Each run is GNU time: user seconds, elapsed seconds, exit code.
# Usage: time_measure.sh <build folder of build_measure.sh> <out file (a Windows or WSL path)>
set -u
B=$1
OUT=$2
PROGS="m_001_check m_001_nocheck m_002_check m_002_nocheck m_004_check m_004_nocheck m_016_check m_016_nocheck m_256_check m_256_nocheck"
TMP=$(mktemp)
: > "$OUT"
echo "# build folder $B; machine $(hostname); started $(date '+%H:%M:%S'); load $(cut -d' ' -f1 /proc/loadavg)" >> "$OUT"
for r in 1 2 3 4 5; do
    for f in $PROGS; do
        P=$B/$f/src/product/$f
        /usr/bin/time -f "%U %e" -o "$TMP" "$P" > /dev/null 2> /dev/null
        rc=$?
        echo "round $r $f user_elapsed $(cat "$TMP" | tail -n 1) rc $rc" >> "$OUT"
    done
done
echo "# finished $(date '+%H:%M:%S'); load $(cut -d' ' -f1 /proc/loadavg)" >> "$OUT"
echo TIME-MEASURE-DONE >> "$OUT"
rm -f "$TMP"
