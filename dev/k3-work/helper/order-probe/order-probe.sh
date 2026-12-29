#!/bin/sh
# order-probe.sh (helper, 29 December 2026; opus's probe of the field order: the letter road and a computed initial value, on 232 and 233D).
# The eight programs ord_*.lm2 of this folder go into the probe tree's kernel-3/programs; order-probe.tsv runs them through the acceptance harness on each tool,
# one case at a time, the short way, no guard (the probe is about the order, not about memory). The expected column is ?: the harness records the exit number
# or the first line of the refusal. The harness's lines and the first bytes of every case's output files are printed here, verbatim.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/order-probe
T=/tmp/k3-helper-bracket-tree
export LMX_CASE_WAY=short
cp "$D"/ord_*.lm2 "$T/lmx-dev/kernel-3/programs/" || { echo "cannot copy the programs"; exit 2; }
mkdir -p /tmp/k3-helper-order-233d || exit 2
for f in lmx lmx.c lmx.lmx lmx.build; do cp "/tmp/k3-fifth-v233g/b/3/$f" /tmp/k3-helper-order-233d/ || { echo "cannot copy $f of 233D"; exit 2; }; done
CASES="ord_letter_above_const ord_letter_below_const ord_letter_above_comp ord_letter_below_comp ord_comp_above_run ord_comp_below_run ord_comp_above_root ord_comp_below_root"
run_tool() {
  tag=$1; tool=$2
  OUT=/tmp/k3-coder-helper-order-probe-r1-$tag
  if [ -e "$OUT" ]; then echo "out exists, not run: $OUT"; return 2; fi
  echo "== tool $tag: $tool"
  bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$tool" "$OUT" --jobs 1 --table "$D/order-probe.tsv" $CASES
  echo "== harness exit $? for $tag"
  find "$OUT" -maxdepth 2 -type f 2>/dev/null | head -n 80
  for c in $CASES; do
    for g in tool.err tool.out run.err run.out; do
      f="$OUT/$c/$g"
      if [ -s "$f" ]; then echo "-- $tag $c $g:"; head -c 400 "$f"; echo; fi
    done
  done
}
run_tool 232 /tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx
run_tool 233d /tmp/k3-helper-order-233d/lmx
echo "== order probe done $(date +%H:%M:%S)"
