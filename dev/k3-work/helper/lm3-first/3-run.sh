#!/bin/sh
# 3-run.sh STAMP NAME: runs the built runner lm3 with the path runs/NAME as its one word on standard input (helper, 25 December 2026).
# It keeps the runner's stdout in runs/NAME.out, its stderr in runs/NAME.err and its exit code in runs/NAME.code.
S=${1:?the stamp}
N=${2:?the case name}
T=/tmp/k3-helper-lm3-217-$S
CASE=$T/case-lm3
RUNS=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/lm3-first/runs
[ -x "$CASE/product/lmx" ] || { echo "no built runner: $CASE/product/lmx" >&2; exit 2; }
[ -f "$RUNS/$N" ] || { echo "no text: $RUNS/$N" >&2; exit 2; }
cd "$CASE" || exit 2
ulimit -v $((1212 * 1024))
printf '%s\n' "$RUNS/$N" | timeout 120 "$CASE/product/lmx" > "$RUNS/$N.out" 2> "$RUNS/$N.err"
rc=$?
echo "$rc" > "$RUNS/$N.code"
echo "exit $rc"
echo "--- stdout:"; cat "$RUNS/$N.out"
echo "--- stderr:"; cat "$RUNS/$N.err"
