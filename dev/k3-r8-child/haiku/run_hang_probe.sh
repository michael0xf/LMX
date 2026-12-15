#!/bin/bash
# Probe of K3-EXECUTOR-R8-CHILD: R0's parser lane (the first OS thread the process creates, in open) is replaced by a thread that
# never ends, a child that stops ticking. The watchdog test ExecutorCheck\watchdog\run runs against it.
#
# Usage (Git Bash, repository root as the current directory):  bash dev/k3-r8-child/haiku/run_hang_probe.sh
# Generated files go to build/k3-r8-child/ (ignored by git). Windows GCC, llp64, 120 s external limit.
#
# What it shows today: the process is aborted by R0's watchdog after about 10 s (the close deadline), with the message
# "the overall close deadline expired with the close still running". No refusal comes from the child's own limit (slot.limit).
# What it must show after the carrier's "thread finished" flag and the non-blocking refusal before the child join: a refusal
# within the child's slot.limit (the close returns with the child kept), and no abort.
set -u
ROOT="$(pwd)"
OUT="$ROOT/build/k3-r8-child"
mkdir -p "$OUT"
python -B lmx-dev/bootstrap/bootstrap.py lmx-dev/kernel-3/kernel lmx-dev/kernel-3/tests/executor.lm2 \
    --entry 'ExecutorCheck\watchdog\run' --data-model llp64 --target-os win -o "$OUT/hang_wd.c" > "$OUT/translate.log" 2>&1
echo "translate exit $?"
gcc -std=gnu99 -w -pthread -o "$OUT/hang_wd.exe" "$OUT/hang_wd.c" dev/k3-r8-child/haiku/hang_child.c \
    -Wl,--wrap=__imp_CreateThread > "$OUT/cc.log" 2>&1
echo "cc exit $?"
START=$(date +%s)
timeout 120 "$OUT/hang_wd.exe" > "$OUT/run.log" 2>&1
RC=$?
END=$(date +%s)
echo "run exit $RC after $((END - START)) s"
head -n 4 "$OUT/run.log"
