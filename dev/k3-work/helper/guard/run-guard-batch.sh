#!/bin/sh
# run-guard-batch.sh LISTFILE NAME (helper, 29 December 2026; opus, 09:18): the cases of LISTFILE by the ordinary tool of jm232 (tool-gcc, untouched:
# its binary is named lmx with lmx.c, lmx.build and lmx.lmx beside it), LMX_CASE_WAY=short, and each case's PRODUCT run under the guard (LD_PRELOAD=guard.so).
# The tool itself gets no LD_PRELOAD (the copy of the harness changes the two product-run lines only; see patch-harness.py).
# Output: /tmp/k3-coder-helper-guard-NAME (results.tsv at its end; each case's result.tsv when the case ends).
set -u
LIST=$1
NAME=$2
OUT=/tmp/k3-coder-helper-guard-$NAME
[ -s "$LIST" ] || { echo "no list $LIST" >&2; exit 2; }
[ -e "$OUT" ] && { echo "out exists: $OUT" >&2; exit 2; }
export LMX_CASE_WAY=short
export LMX_GUARD=/tmp/k3-helper-guard/guard.so
export LMX_PRODUCT_VMEM_KIB=8388608
export LMX_LIBRARIES=/tmp/k3-helper-l232n/tree/third_party/lmx_c99_compact/vendor
# shellcheck disable=SC2046
bash /tmp/k3-helper-guard-tree/tools/lmx_dev/acceptance_by_tool_wsl.sh /tmp/k3-helper-guard-tree /tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx "$OUT" --jobs 1 --table /mnt/c/Nyasha_Planet/LMX/dev/k3-work/opus/base232/acceptance_cases-232.tsv $(cat "$LIST")
code=$?
echo "== guard batch $NAME: harness exit $code ; results $OUT/results.tsv"
exit $code
