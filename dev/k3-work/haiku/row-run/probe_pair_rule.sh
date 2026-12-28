#!/bin/bash
# probe_pair_rule.sh (haiku, 28 December 2026): the pair test on the graph1 scratch tree with the rule-converted corpus
# (dev/k3-work/haiku/pair/lmx-dev/kernel-3/tests/pair-corpus.txt), translated and run with the jg1 tool. The corpus is read at run time;
# the scratch tree gets graph1's corpus back afterwards (kept in /tmp/k3-haiku-pair-corpus-graph1.txt).
set -u
T=/tmp/k3-haiku-graph1/tree
BAK=/tmp/k3-haiku-pair-corpus-graph1.txt
cp "$T/lmx-dev/kernel-3/tests/pair-corpus.txt" "$BAK" || exit 2
cp /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/pair/lmx-dev/kernel-3/tests/pair-corpus.txt "$T/lmx-dev/kernel-3/tests/pair-corpus.txt" || exit 2
bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/row-run/row_run.sh "$T" /tmp/k3-coder-fast-jg1/generations/b/3/lmx pair.lm2 'Pair\run' /tmp/k3-coder-haiku-pair-rule
cp "$BAK" "$T/lmx-dev/kernel-3/tests/pair-corpus.txt"
echo "scratch corpus restored to graph1's"
