#!/bin/sh
# helper, 24 December 2026: share 0, the user time of the two starts, in pairs: P0 (the whole text, as today) and P1 (the program's text
# only, hand-made) run one after the other, N pairs; GNU time per run (user, system, elapsed seconds, max resident KiB); the load and the free
# memory before and after each pair. Usage: start-pairs.sh P0_FOLDER P1_FOLDER N OUT  (each folder holds lmx and lmx.lmx)
set -u
P0=${1:?}
P1=${2:?}
N=${3:-5}
OUT=${4:?}
rm -rf "$OUT" && mkdir -p "$OUT/run0" "$OUT/run1" || exit 2
cp "$P0/lmx" "$P0/lmx.lmx" "$OUT/run0/" && cp "$P1/lmx" "$P1/lmx.lmx" "$OUT/run1/" || exit 2
k=0
while [ "$k" -lt "$N" ]; do
    k=$((k + 1))
    echo "pair $k before: load $(cut -d' ' -f1-3 /proc/loadavg) free $(free -m | awk '/Mem:/{print $7}') MiB" >> "$OUT/pairs.txt"
    (cd "$OUT/run0" && /usr/bin/time -f "%U %S %e %M" -o "$OUT/p0-$k.txt" ./lmx > "$OUT/p0-out-$k.txt" 2>&1; echo "exit $?" >> "$OUT/p0-$k.txt")
    (cd "$OUT/run1" && /usr/bin/time -f "%U %S %e %M" -o "$OUT/p1-$k.txt" ./lmx > "$OUT/p1-out-$k.txt" 2>&1; echo "exit $?" >> "$OUT/p1-$k.txt")
    echo "pair $k after: load $(cut -d' ' -f1-3 /proc/loadavg) free $(free -m | awk '/Mem:/{print $7}') MiB" >> "$OUT/pairs.txt"
    echo "pair $k: p0 [$(tr '\n' ' ' < "$OUT/p0-$k.txt")] p1 [$(tr '\n' ' ' < "$OUT/p1-$k.txt")]" >> "$OUT/pairs.txt"
done
echo "end" >> "$OUT/pairs.txt"
