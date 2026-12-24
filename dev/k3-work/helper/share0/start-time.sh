#!/bin/sh
# helper, 24 December 2026: the START of one tool (its binary with no arguments, in a folder that holds its graph beside it, `lmx.lmx`):
# N runs, each with GNU time (user, system, wall seconds and max RSS in KiB), and the load and the free memory before and after.
# Use it only in a quiet window and with Haiku's GO for the time measurement (REQUEST-START). Usage: start-time.sh BIN_DIR [N] OUT
set -u
BIN_DIR=${1:?}
N=${2:-5}
OUT=${3:?}
rm -rf "$OUT" && mkdir -p "$OUT/run" || exit 2
cp "$BIN_DIR/lmx" "$OUT/run/lmx" && cp "$BIN_DIR/lmx.lmx" "$OUT/run/lmx.lmx" || exit 2
echo "before: load $(cut -d' ' -f1-3 /proc/loadavg) free $(free -m | awk '/Mem:/{print $7}') MiB" > "$OUT/times.txt"
k=0
while [ "$k" -lt "$N" ]; do
    k=$((k + 1))
    ( cd "$OUT/run" && /usr/bin/time -f "%U %S %e %M" -o "$OUT/t$k.txt" ./lmx > "$OUT/out$k.txt" 2>&1; echo "exit $?" >> "$OUT/t$k.txt" )
    echo "run $k: $(tr '\n' ' ' < "$OUT/t$k.txt")" >> "$OUT/times.txt"
done
echo "after: load $(cut -d' ' -f1-3 /proc/loadavg) free $(free -m | awk '/Mem:/{print $7}') MiB" >> "$OUT/times.txt"
