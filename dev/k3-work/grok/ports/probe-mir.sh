#!/bin/sh
# Compile and run the seed and compact loader through c2m.
set -eu
root=/mnt/c/Nyasha_Planet/LMX
c2m=/home/mtk/.local/opt/mir-b1360f38/c2m
work=/tmp/lmx-ports
seed=$root/seed/linux
stage=${COMPACT_STAGE:-$work/compact-stage}
mkdir -p "$work/mir" "$work/mir-compact"
echo "=== MIR seed with libatomic ==="
"$c2m" -dD_GNU_SOURCE "$seed/lmx.c" -latomic -lm -ei >"$work/mir/seed-run.log" 2>&1 || true
# c2m takes -Dname, not -dD. Retry the documented form.
set +e
"$c2m" -D_GNU_SOURCE "$seed/lmx.c" -latomic -lm -ei >"$work/mir/seed-run.log" 2>&1
seed_status=$?
set -e
echo "seed interpreter exit $seed_status"
tail -20 "$work/mir/seed-run.log"
if [ -s "$stage/embedded.c" ]; then
    echo "=== MIR compact loader ==="
    set +e
    "$c2m" -D_GNU_SOURCE -I"$stage" "$stage/embedded.c" -latomic -lm -ei >"$work/mir-compact/run.log" 2>&1
    compact_status=$?
    set -e
    echo "compact interpreter exit $compact_status"
    tail -30 "$work/mir-compact/run.log"
fi
