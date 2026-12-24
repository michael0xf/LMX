#!/bin/sh
# Read-only: print regions of the archived tree of main dc29fac81 with absolute line numbers (helper astra-a).
cd /tmp/k3-helper-astra-a/tree || exit 2
region() { echo "== $1 lines $2-$3"; awk -v a="$2" -v b="$3" 'NR>=a && NR<=b { printf "%d: %s\n", NR, $0 }' "$1"; }
region lmx-dev/kernel-3/kernel/tool.lm2 782 826
region lmx-dev/kernel-3/kernel/catalogue.lm2 1 40
region lmx-dev/kernel-3/kernel/catalogue.lm2 366 400
echo "== graph and rows writes: lmx.lmx / lmx.rows / .rows / sources names"
grep -nE 'lmx\.lmx|lmx\.rows|rows_path|\.rows|Count\\read' lmx-dev/kernel-3/kernel/tool.lm2 lmx-dev/kernel-3/kernel/catalogue.lm2 | head -n 40
