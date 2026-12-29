#!/bin/sh
# probe-print-out.sh (helper, 29 December 2026; the first use of the output check (opus): the four print rows with <name>.out beside their programs). The
# harness is the repo's acceptance_by_tool_wsl.sh (its verdict compares run.out byte for byte when the file is there), copied into the probe tree; the programs
# and their .out files go beside each other into the tree's kernel-3/programs. The rows are print-r2.tsv's. Expected here: the root rows fail as OUTPUT (print
# prints nothing yet); the compiled rows are refused by the tool (exit 15) before any output is compared.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/print
REPO=/mnt/c/Nyasha_Planet/LMX
T=/tmp/k3-helper-bracket-tree
export LMX_CASE_WAY=short
cp "$REPO/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" || exit 2
cp "$D"/programs/pr_print_number_root.lm2 "$D"/programs/pr_print_values_root.lm2 "$D"/programs/pr_print_number_run.lm2 "$D"/programs/pr_print_values_run.lm2 "$D"/programs/pr_print_number_root.out "$D"/programs/pr_print_values_root.out "$D"/programs/pr_print_number_run.out "$D"/programs/pr_print_values_run.out "$T/lmx-dev/kernel-3/programs/" || exit 2
OUT=/tmp/k3-coder-helper-print-out-r1
[ -e "$OUT" ] && { echo "out exists: $OUT"; exit 2; }
CASES="pr_print_number_root pr_print_values_root pr_print_number_run pr_print_values_run"
bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" /tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx "$OUT" --jobs 1 --table "$D/print-r2.tsv" $CASES
echo "== harness exit $?"
for c in $CASES; do echo "-- $c run.out: $(head -c 120 "$OUT/$c/run.out" 2>/dev/null | od -An -c | tr -s ' ' | head -c 160)"; done
echo "== print-out probe done $(date +%H:%M:%S)"
