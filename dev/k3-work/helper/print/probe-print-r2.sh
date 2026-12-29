#!/bin/sh
# probe-print-r2.sh (helper, 29 December 2026; fable_pc's request: the print probe checks the printed bytes and the exit code). The six programs of print/programs
# go into the probe tree beside the tests; print-r2.tsv runs them through the acceptance harness on 232 (the exit is the harness's verdict); then every case's
# run.out is compared byte for byte with its expected bytes (print-r2-expected.tsv). The first bytes of each case's tool.out are printed here.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/print
T=/tmp/k3-helper-bracket-tree
export LMX_CASE_WAY=short
cp "$D"/programs/pr_print_number_root.lm2 "$D"/programs/pr_print_values_root.lm2 "$D"/programs/pr_print_number_run.lm2 "$D"/programs/pr_print_values_run.lm2 "$D"/programs/pr_print_call_path_root.lm2 "$D"/programs/pr_print_call_path_run.lm2 "$T/lmx-dev/kernel-3/programs/" || exit 2
OUT=/tmp/k3-coder-helper-print-probe-r2
[ -e "$OUT" ] && { echo "out exists: $OUT"; exit 2; }
CASES="pr_print_number_root pr_print_values_root pr_print_number_run pr_print_values_run pr_print_call_path_root pr_print_call_path_run"
bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" /tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx "$OUT" --jobs 1 --table "$D/print-r2.tsv" $CASES
echo "== harness exit $?"
grep -v '^#' "$D/print-r2-expected.tsv" | while IFS="$(printf '\t')" read -r c fmt; do
  [ -n "$c" ] || continue
  printf "$fmt" > "$OUT/$c.expected"
  if [ -f "$OUT/$c/run.out" ] && cmp -s "$OUT/$c.expected" "$OUT/$c/run.out"; then
    echo "BYTES $c: PASS"
  else
    echo "BYTES $c: FAIL expected [$(od -An -c "$OUT/$c.expected" | tr -s ' ')] got [$(od -An -c "$OUT/$c/run.out" 2>/dev/null | tr -s ' ')]"
  fi
done
for c in $CASES; do echo "-- $c tool.out: $(head -c 200 "$OUT/$c/tool.out" 2>/dev/null | tr '\n' ' ')"; done
echo "== print probe r2 done $(date +%H:%M:%S)"
