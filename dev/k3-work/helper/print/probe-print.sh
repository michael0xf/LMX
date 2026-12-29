#!/bin/sh
# probe-print.sh (helper, 29 December 2026; fable_pc's order): the single-value print probe on both roads (pr_print_number_run, compiled, and pr_print_number_root,
# the root twin): print(42) by the release tool (tool-gcc, LMX_CASE_WAY=short), each product under guard.so. print is not connected to the library yet (fable_pc:
# after finder's answer), so the probe shows what the rest does (format, the bytes, the line end). Output: /tmp/k3-coder-helper-print-probe-r1; the printed
# text is in each case's run.out, the stop words in run.err. The result goes to fable_pc in one line.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper
T=/tmp/k3-helper-bracket-tree
export LMX_CASE_WAY=short LMX_GUARD=/tmp/k3-helper-guard/guard.so LMX_PRODUCT_VMEM_KIB=8388608
cp "$D/print/programs/pr_print_number_run.lm2" "$D/print/programs/pr_print_number_root.lm2" "$D/print/programs/pr_print_values_run.lm2" "$D/print/programs/pr_print_values_root.lm2" "$T/lmx-dev/kernel-3/programs/" || exit 2
printf 'pr_print_number_run\t../programs/pr_print_number_run.lm2\tPrPrint\\run\t0\tone value: print(42), output 42\npr_print_number_root\t../programs/pr_print_number_root.lm2\t-\t0\troot twin: print(42), output 42\npr_print_values_run\t../programs/pr_print_values_run.lm2\tPrPrint\\run\t0\tone group: print((6 9)), output 6 9\npr_print_values_root\t../programs/pr_print_values_root.lm2\t-\t0\troot twin: print((6 9)), output 6 9\n' > "$D/print/probe-print.tsv"
OUT=/tmp/k3-coder-helper-print-probe-r1
[ -e "$OUT" ] && { echo "out exists: $OUT"; exit 2; }
bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" /tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx "$OUT" --jobs 1 --table "$D/print/probe-print.tsv" pr_print_number_run pr_print_number_root pr_print_values_run pr_print_values_root
echo "== print probe harness exit $?"
for c in pr_print_number_run pr_print_number_root pr_print_values_run pr_print_values_root; do
  echo "== $c: verdict $(head -n 1 "$OUT/$c/result.tsv" 2>/dev/null | cut -f2- | cut -c1-200)"
  echo "   stdout: [$(head -c 200 "$OUT/$c/run.out" 2>/dev/null)] stderr: [$(head -c 200 "$OUT/$c/run.err" 2>/dev/null)]"
done
