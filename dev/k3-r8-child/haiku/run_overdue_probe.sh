#!/bin/bash
# Probe runner for K3-EXECUTOR-R8-CHILD cases (i) and (ii). Usage: bash dev/k3-r8-child/haiku/run_overdue_probe.sh finish|hang
# finish: the parser lane ends at 3 s (case i). hang: it never ends (case ii, the watchdog aborts at 10 s).
set -u
MODE="${1:-finish}"
ROOT="$(pwd)"
OUT="$ROOT/build/k3-r8-child"
mkdir -p "$OUT"
if [ "$MODE" = "finish" ]; then FIXTURE="dev/k3-r8-child/haiku/hang_child_finish.c"; else FIXTURE="dev/k3-r8-child/haiku/hang_child.c"; fi
python -B lmx-dev/bootstrap/bootstrap.py lmx-dev/kernel-3/kernel dev/k3-r8-child/haiku/overdue_probe.lm2 \
    --entry 'OverdueProbe\run\run' --data-model llp64 --target-os win -o "$OUT/overdue_$MODE.c" > "$OUT/overdue_${MODE}_translate.log" 2>&1
echo "translate exit $?"
gcc -std=gnu99 -w -pthread -o "$OUT/overdue_$MODE.exe" "$OUT/overdue_$MODE.c" "$FIXTURE" -Wl,--wrap=__imp_CreateThread > "$OUT/overdue_${MODE}_cc.log" 2>&1
echo "cc exit $?"
START=$(date +%s)
timeout 120 "$OUT/overdue_$MODE.exe" > "$OUT/overdue_${MODE}_run.log" 2>&1
RC=$?
END=$(date +%s)
echo "run exit $RC after $((END - START)) s"
cat "$OUT/overdue_${MODE}_run.log"
