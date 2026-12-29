#!/bin/sh
# same.sh TOOL N OUT RECIPE DIR PROGRAM (helper, 29 December 2026; opus's check of the addresses in a result, 29 December: the same translation N times, each
# in its own folder, by the tool's own binary with its text TOOL.lmx beside it; each run's lmx.c and lmx.lmx are compared byte for byte with run 1. Any
# difference is a fault: an address or another run-dependent value got into the result). The check of a release is this script on the kernel and on ten
# programs, twice each. Output: OUT/summary.txt (exits and SAME/DIFF per run); OUT/diff<k>-<file>.txt: the first differing lines of a DIFF. Through room_wsl_q.sh.
set -u
TOOL=$1
N=$2
OUT=$3
RECIPE=$4
DIR=$5
PROG=$6
rm -rf "$OUT"
mkdir -p "$OUT" || exit 2
SUM=$OUT/summary.txt
: > "$SUM"
k=1
while [ "$k" -le "$N" ]; do
    D=$OUT/run$k
    mkdir -p "$D/bin" "$D/out" || exit 2
    cp "$TOOL" "$D/bin/lmx" && cp "$TOOL.lmx" "$D/bin/lmx.lmx" || exit 2
    ( cd "$D/out" && ulimit -s 524288 && timeout 3600 ../bin/lmx "$RECIPE" "$DIR" "$PROG" "$PWD" > run.out 2> run.err )
    echo "run$k: exit $?" >> "$SUM"
    k=$((k + 1))
done
k=2
while [ "$k" -le "$N" ]; do
    for f in lmx.c lmx.lmx; do
        if cmp -s "$OUT/run1/out/$f" "$OUT/run$k/out/$f"; then
            echo "run$k $f: SAME" >> "$SUM"
        else
            echo "run$k $f: DIFF $(cmp "$OUT/run1/out/$f" "$OUT/run$k/out/$f" 2>&1 | head -n 1)" >> "$SUM"
            diff "$OUT/run1/out/$f" "$OUT/run$k/out/$f" | head -n 20 > "$OUT/diff$k-$f.txt"
        fi
    done
    k=$((k + 1))
done
echo "== same done" >> "$SUM"
cat "$SUM"
