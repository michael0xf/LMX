#!/bin/sh
# helper, 24 December 2026: share 0, the user time of a LOOP of N starts of one product, for a start too short for GNU time's 10 ms
# resolution (P1). /usr/bin/time counts the loop's children too. The load and the free memory before and after the loop.
# Usage: start-loop.sh PRODUCT_FOLDER N OUT  (the folder holds lmx and lmx.lmx)
set -u
F=${1:?}
N=${2:?}
OUT=${3:?}
rm -rf "$OUT" && mkdir -p "$OUT/run" || exit 2
cp "$F/lmx" "$F/lmx.lmx" "$OUT/run/" || exit 2
echo "before: load $(cut -d' ' -f1-3 /proc/loadavg) free $(free -m | awk '/Mem:/{print $7}') MiB" > "$OUT/loop.txt"
(cd "$OUT/run" && /usr/bin/time -f "%U %S %e %M" -o "$OUT/time.txt" sh -c "i=0; while [ \$i -lt $N ]; do ./lmx > /dev/null 2>&1; i=\$((i + 1)); done")
echo "loop of $N starts (user system elapsed maxKiB): $(cat "$OUT/time.txt")" >> "$OUT/loop.txt"
echo "after: load $(cut -d' ' -f1-3 /proc/loadavg) free $(free -m | awk '/Mem:/{print $7}') MiB" >> "$OUT/loop.txt"
