#!/bin/sh
# run-bracket.sh (helper, 29 December 2026; coder's bracket-rule probe: 36 cases on refs/opus/232N, compiled and root twin, through fable_pc).
# The cases of bracket-rule.tsv by the release tool (tool-gcc of jm232, LMX_CASE_WAY=short), the products under the guard (LD_PRELOAD=guard.so),
# in the probe copy of the tree /tmp/k3-helper-bracket-tree (its lmx-dev/kernel-3/programs/ holds the programs; tests/ is untouched).
# Output: /tmp/k3-coder-helper-bracket-r1 (results.tsv at its end; each case's result.tsv when the case ends).
set -u
OUT=/tmp/k3-coder-helper-bracket-r1
[ -e "$OUT" ] && { echo "out exists: $OUT" >&2; exit 2; }
export LMX_CASE_WAY=short
export LMX_GUARD=/tmp/k3-helper-guard/guard.so
export LMX_PRODUCT_VMEM_KIB=8388608
T=/tmp/k3-helper-bracket-tree
TABLE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/bracket-rule/bracket-rule.tsv
CASES=$(awk -F'\t' '!/^#/ && NF > 0 {print $1}' "$TABLE")
bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" /tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx "$OUT" --jobs 1 --table "$TABLE" $CASES
code=$?
echo "== bracket probe: harness exit $code ; results $OUT/results.tsv"
exit $code
