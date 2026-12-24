#!/bin/bash
# run_grouping.sh (haiku, 24 December 2026): the five grouping cases (cast in three writings, for in two) checked by the acceptance driver on a copy of
# main (the rows and the test files go into the copy only; the kernel is main's, unchanged since befda36a8, so product 2 of befda36a8 is main's tool).
set -u
CK=/tmp/k3-haiku-cast-tree
G=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/grouping
TOOL=/tmp/k3-haiku-gen-befda36a8/b/3/lmx
OUT=/tmp/k3-coder-haiku-grouping
[ -d "$CK" ] || { echo "no copy $CK"; exit 2; }
for f in grp_cast_noparen grp_cast_paren grp_cast_double_paren grp_for_short grp_for_block; do cp "$G/$f.lm2" "$CK/lmx-dev/kernel-3/tests/$f.lm2" || exit 2; done
if ! grep -q '^grp_cast_paren' "$CK/tools/lmx_dev/acceptance_cases.tsv"; then cat "$G/rows.tsv" >> "$CK/tools/lmx_dev/acceptance_cases.tsv"; fi
bash "$CK/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$CK" "$TOOL" "$OUT" grp_cast_noparen grp_cast_paren grp_cast_double_paren grp_for_short grp_for_block
echo "GROUPING-END $(date +%H:%M:%S)"
