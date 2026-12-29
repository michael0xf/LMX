#!/bin/sh
# probe-settle-count.sh (helper, 29 December 2026; fifth's request): the counts of settle-count.py on the start (no arguments) of the -g build lmx_g in
# /tmp/k3-helper-wait (its lmx.c is the one the lines 36673, 36749, 36770 come from). The counts are algorithmic (the same source), not the 233D binary's own
# (that binary has no symbols); the output goes to settle-counts.txt beside this script.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/wait-cost
W=/tmp/k3-helper-wait
cd "$W" || exit 2
gdb -batch -x "$D/settle-count.gdb" ./lmx_g > settle-gdb.out 2>&1
echo "gdb exit $?"
grep "^COUNTS" settle-gdb.out | tee "$D/settle-counts.txt"
grep -c "SETTLE-COUNT armed" settle-gdb.out
echo "== settle count done $(date +%H:%M:%S)"
