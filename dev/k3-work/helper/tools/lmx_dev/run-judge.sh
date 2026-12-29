#!/bin/sh
# run-judge.sh (helper, 29 December 2026; sonnet's request through opus): the judge of the price of a small translation on sonnet's two builds, one after the other:
# sonnett1o without a base, then sonnett2b against the sonnett1o table (red expected: 323 s and 488 extra thunks, per sonnet). Tables in /tmp/k3-helper-judge.
# The base for 232N is added after the release. One place, through room_wsl_q.sh.
set -u
S=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/tools/lmx_dev/translate_cost.sh
O=/tmp/k3-helper-judge
mkdir -p "$O" || exit 2
bash "$S" /tmp/k3-coder-fast-sonnett1o/generations/b/3 /tmp/k3-tree-sonnet-t1o > "$O/t1o.tsv" 2> "$O/t1o.err"
echo "== judge t1o: exit $? ; table $O/t1o.tsv"
bash "$S" /tmp/k3-coder-fast-sonnett2b/generations/b/3 /tmp/k3-tree-sonnet-t2b "$O/t1o.tsv" > "$O/t2b.tsv" 2> "$O/t2b.err"
echo "== judge t2b against t1o: exit $? ; table $O/t2b.tsv"
cat "$O/t1o.tsv" "$O/t2b.tsv"
