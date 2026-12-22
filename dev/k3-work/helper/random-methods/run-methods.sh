#!/bin/sh
# run-methods.sh (helper, 22 December 2026): one translation of the random-methods check (gen_methods.py output).
# The tree: base.tar (git archive of the published commit, lmx-dev/kernel-3) + the interpreter of fifth's committed folder
# (kernel/interpreter.lm2, commit 5955ed4f4: the full interpreter; main has its first slice) + the generated test in tests/.
# The acceptance driver translates the test's closure with the shared tool, compiles it and runs it; the case passes when
# the run exits 0: the three values agree for every method, and the control fails exactly once.
# Waits for free memory >= 1500 MiB, as every translation of the helper does.
# usage: sh run-methods.sh REPO RUN CASE
#   REPO  the checkout (WSL form of C:\Nyasha_Planet\LMX)
#   RUN   the WSL folder dev/k3-work/helper/run/methods (base.tar, the tree, the log)
#   CASE  a row of random-methods/methods.tsv
REPO=$1
R=$2
CASE=$3
TABLE=${4:-$REPO/dev/k3-work/helper/random-methods/methods.tsv}
TREE=$R/methods-tree
OUT=/tmp/k3-coder-helper-methods-$CASE
LOG=$R/methods-$CASE.log
GEN=$REPO/dev/k3-work/helper/random-methods/out
say() { echo "$(date +%H:%M:%S) $*" >> "$LOG"; }
avail() { free -m | awk '/Mem:/{print $7}'; }
: > "$LOG"
rm -rf "$TREE"
mkdir -p "$TREE"
tar -xf "$R/base.tar" -C "$TREE" || { say "STOP: base.tar does not extract"; exit 1; }
cp "$REPO/dev/k3-work/fifth/kernel-3/kernel/interpreter.lm2" "$TREE/lmx-dev/kernel-3/kernel/interpreter.lm2" || { say "STOP: the interpreter file is missing"; exit 1; }
cp "$GEN/$CASE.lm2" "$TREE/lmx-dev/kernel-3/tests/$CASE.lm2" || { say "STOP: the generated test is missing"; exit 1; }
say "tree made from base.tar, fifth's interpreter.lm2 and the generated test $CASE.lm2"
while [ "$(avail)" -lt 1500 ]; do
  say "wait: available $(avail) MiB, below 1500"
  sleep 10
done
say "start $CASE load=$(cut -d' ' -f1-3 /proc/loadavg) available=$(avail) MiB"
rm -rf "$OUT"
bash "$REPO/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$TREE" /home/mtk/k3-tool/lmx "$OUT" --jobs 1 \
  --table "$TABLE" "$CASE" > "$R/methods-$CASE.out" 2>&1
code=$?
say "end $CASE driver exit=$code load=$(cut -d' ' -f1-3 /proc/loadavg)"
say "result: $(grep -E "$CASE" "$R/methods-$CASE.out" | tail -n 1)"
