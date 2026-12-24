#!/bin/bash
# room_among_acc.sh (haiku, 24 December 2026): the acceptance sample of the among check by the tool of each tree (the generations of room_among.sh are
# those of /tmp/k3-haiku-gen-among-*), with the out folders under /tmp/k3-coder-* as the driver asks; then compare_outputs.py case by case.
# Nothing is removed; the out folders must not exist.
set -u
A=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/among
B=/tmp/k3-haiku-among-base2
V=/tmp/k3-haiku-among-var2
G1=/tmp/k3-haiku-gen-among-base2
G2=/tmp/k3-haiku-gen-among-var2
CASES=$(cat "$A/sample-cases.txt")
OB=/tmp/k3-coder-haiku-among-acc-base
OV=/tmp/k3-coder-haiku-among-acc-var
if [ ! -d "$OB" ]; then
  bash "$B/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$B" "$G1/b/3/lmx" "$OB" --jobs 3 $CASES > /tmp/k3-haiku-among-acc-base.log 2>&1
  rc=$?
  echo "ACC-BASE-END $(date +%H:%M:%S) exit $rc"
fi
if [ ! -d "$OV" ]; then
  bash "$V/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$V" "$G2/b/3/lmx" "$OV" --jobs 3 $CASES > /tmp/k3-haiku-among-acc-var.log 2>&1
  rc=$?
  echo "ACC-VAR-END $(date +%H:%M:%S) exit $rc"
fi
python3 -I -B "$A/compare_outputs.py" "$OB" "$OV" "$A/RESULTS-sample.tsv"
echo "AMONG-ACC-END $(date +%H:%M:%S)"
