#!/bin/sh
# run-on-tree.sh (helper, 22 December 2026): one translation of a prepared checkout by a given tool. ROOT holds lmx-dev/kernel-3
# with the generated test in its tests folder; the acceptance driver translates the case's closure with TOOL, compiles it and
# runs it. The case passes on exit 0: the three values agree for every method, and the control fails exactly once.
# Waits for free memory >= 1500 MiB before the translation starts.
# usage: sh run-on-tree.sh ROOT TOOL CASE TABLE LOG
#   ROOT   the checkout (WSL form), e.g. dev/k3-work/helper/run/methods/j100
#   TOOL   the translator binary (WSL form)
#   CASE   a row of the table
#   TABLE  the table file (WSL form)
#   LOG    the runner's log; the driver's own output goes to LOG.out
ROOT=$1
TOOL=$2
CASE=$3
TABLE=$4
LOG=$5
OUT=/tmp/k3-coder-helper-tree-$CASE
say() { echo "$(date +%H:%M:%S) $*" >> "$LOG"; }
avail() { free -m | awk '/Mem:/{print $7}'; }
: > "$LOG"
while [ "$(avail)" -lt 1500 ]; do
  say "wait: available $(avail) MiB, below 1500"
  sleep 10
done
say "start $CASE with $TOOL load=$(cut -d' ' -f1-3 /proc/loadavg) available=$(avail) MiB"
rm -rf "$OUT"
bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/acceptance_by_tool_wsl.sh "$ROOT" "$TOOL" "$OUT" --jobs 1 --table "$TABLE" "$CASE" > "$LOG.out" 2>&1
code=$?
say "end $CASE driver exit=$code load=$(cut -d' ' -f1-3 /proc/loadavg)"
say "result: $(grep -E "^$CASE" "$LOG.out" | tail -n 1)"
