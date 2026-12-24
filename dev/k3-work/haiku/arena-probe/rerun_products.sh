#!/bin/bash
# rerun_products.sh (haiku, 24 December 2026): the three instrumented products of arena_probe.sh, run again with their text beside them (lmx.lmx),
# and the interpreted wrapper case (count's case_one.sh, index 277 = running_answer) with the instrumented wrapper and its texts.
set -u
TREE=/tmp/k3-haiku-tree-f9373e0f9
O=/tmp/k3-haiku-arena
P=/tmp/k3-haiku-arena-probe
COUNT=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count/run
MODS=$(cd "$TREE" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
for n in data_rows two_threads post_named; do
  mkdir -p "$O/run-$n"
  ( cd "$TREE" && ulimit -v 1241088 && env LMX_KERNEL_TEST_ROOT="$TREE" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE="$n" LMX_KERNEL_TEST_OUT="$O/run-$n" timeout 120 "$O/$n/lmx" > "$O/$n.out" 2> "$O/$n.err" )
  echo "run $n: exit $?"
done
bash "$COUNT/case_one.sh" "$P" "$TREE" 277
echo "PROBE2-END $(date +%H:%M:%S)"
