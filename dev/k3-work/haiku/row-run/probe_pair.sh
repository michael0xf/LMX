#!/bin/bash
# probe_pair.sh (haiku, 28 December 2026): the pair test (tests/pair.lm2, Pair\run) on the graph1 scratch tree.
# 1. translated and run with its own corpus (graph1's pair-corpus.txt); 2. the same product run again with my converted corpus
# (the corpus is read at run time from the tree), then the scratch tree gets graph1's corpus back. Tool: the jg1 tool.
set -u
OUT=/tmp/k3-coder-haiku-pair
T=/tmp/k3-haiku-graph1/tree
bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/row-run/row_run.sh "$T" /tmp/k3-coder-fast-jg1/generations/b/3/lmx pair.lm2 'Pair\run' "$OUT" || exit 1
cp "$T/lmx-dev/kernel-3/tests/pair-corpus.txt" "$OUT/pair-corpus.graph1.txt" || exit 2
cp /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/parser-tests/lmx-dev/kernel-3/tests/pair-corpus.txt "$T/lmx-dev/kernel-3/tests/pair-corpus.txt" || exit 2
( export LMX_KERNEL_TEST_ROOT="$T"; cd "$OUT/product" && timeout 900 ./lmx ) > "$OUT/run-converted.out" 2> "$OUT/run-converted.err"
echo "converted corpus run exit $?"
cp "$OUT/pair-corpus.graph1.txt" "$T/lmx-dev/kernel-3/tests/pair-corpus.txt"
echo "scratch corpus restored to graph1's"
