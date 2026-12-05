#!/bin/bash
# coder, 5 December 2026. The wide set of a stage as soon as its build has ended: wait for the kernel self-tests line
# of wsl_s5_full.sh (or the free lock and LW-BUILT), then run wsl_wide_run.sh.   bash wsl_wide_after_build.sh LABEL
# Run inside WSL. Bounded wait: LIMIT minutes. The author's rule of 5 Dec 2026: a stop for memory is no stop.
set -u
L=$1
case "$L" in ""|*[!A-Za-z0-9_-]*) echo "invalid label: $L"; exit 2 ;; esac
LIMIT=${2:-60}
B=/opt/apps/LMX/build2/opus-lw
LOCK=/opt/apps/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d
n=0
while :; do
  if [ -f "$B/$L-selftests.out" ] && grep -q "kernel self-tests:" "$B/$L-selftests.out"; then
    break
  fi
  if grep -q "^LW-BUILT" "$B/$L-build.out" 2>/dev/null && [ ! -e "$LOCK" ]; then
    break
  fi
  if grep -q "^LW-STOPPED" "$B/$L-build.out" 2>/dev/null; then
    echo "the build of $L stopped; no wide set"; exit 3
  fi
  n=$((n + 1))
  if [ "$n" -ge "$LIMIT" ]; then
    echo "TIMEOUT: the build of $L has not ended in $LIMIT minutes"; exit 4
  fi
  sleep 60
done
tail -n 2 "$B/$L-selftests.out" 2>/dev/null | cut -c1-120
n=0
while [ -e "$LOCK" ]; do
  n=$((n + 1))
  if [ "$n" -ge 30 ]; then
    echo "the machine lock is still held 30 minutes after the build of $L; no wide set"; exit 4
  fi
  sleep 60
done
bash /mnt/c/Nyasha_Planet/LMX/dev/pointer_forms/coder/p2911/wsl_wide_run.sh "$L"
