#!/bin/sh
# run-judge-t2b.sh (helper, 29 December 2026; sonnet, 09:48): the judge of sonnet's t2b alone, against the t1o table (t1o is complete and kept).
# The native translation runs first; its callgrind is skipped when the native cpu time or peak is red (translate_cost.sh). Output: /tmp/k3-helper-judge/t2b.tsv.
set -u
S=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/tools/lmx_dev/translate_cost.sh
O=/tmp/k3-helper-judge
mkdir -p "$O" || exit 2
bash "$S" /tmp/k3-coder-fast-sonnett2b/generations/b/3 /tmp/k3-tree-sonnet-t2b "$O/t1o.tsv" > "$O/t2b.tsv" 2> "$O/t2b.err"
code=$?
echo "== judge t2b against t1o: exit $code"
cat "$O/t2b.tsv"
