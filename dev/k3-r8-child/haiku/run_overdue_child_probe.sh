#!/bin/bash
# Runner for K3-EXECUTOR-R8-CHILD cases (i) and (ii) with a finite-limit child (overdue_child_probe.lm2).
# Usage: bash dev/k3-r8-child/haiku/run_overdue_child_probe.sh finish|hang
set -u
MODE="${1:-finish}"
ROOT="$(pwd)"
OUT="$ROOT/build/k3-r8-child"
mkdir -p "$OUT"
if [ "$MODE" = "finish" ]; then FIXTURE="dev/k3-r8-child/haiku/child_finish_second.c"; else FIXTURE="dev/k3-r8-child/haiku/child_hang_second.c"; fi
python -B lmx-dev/bootstrap/bootstrap.py lmx-dev/kernel-3/kernel dev/k3-r8-child/haiku/overdue_child_probe.lm2 \
    --entry "OverdueChildProbe\\$MODE\\run\\run" --data-model llp64 --target-os win -o "$OUT/child_$MODE.c" > "$OUT/child_${MODE}_translate.log" 2>&1
echo "translate exit $?"
gcc -std=gnu99 -w -pthread -o "$OUT/child_$MODE.exe" "$OUT/child_$MODE.c" "$FIXTURE" -Wl,--wrap=__imp_CreateThread > "$OUT/child_${MODE}_cc.log" 2>&1
echo "cc exit $?"
START=$(date +%s)
timeout 120 "$OUT/child_$MODE.exe" > "$OUT/child_${MODE}_run.log" 2>&1
RC=$?
END=$(date +%s)
echo "run exit $RC after $((END - START)) s"
cat "$OUT/child_${MODE}_run.log"
