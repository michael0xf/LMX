#!/bin/bash
# probe_pair_verify.sh (haiku, 28 December 2026): the pair test with the rule-converted corpus and the kinds table with the three
# counts that the listed sources move, run as the compiled product of the rule run (jg1; /tmp/k3-coder-haiku-pair-rule/product/lmx).
# Both files are read at run time. The scratch tree gets graph1's files back afterwards.
set -u
T=/tmp/k3-haiku-graph1/tree
D=/tmp/k3-coder-haiku-pair-verify
rm -rf "$D" && mkdir -p "$D" || exit 2
cp "$T/lmx-dev/kernel-3/tests/pair-corpus.txt" "$D/corpus.graph1.txt" || exit 2
cp "$T/lmx-dev/kernel-3/tests/pair-refused.lm2" "$D/refused.graph1.lm2" || exit 2
cp /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/pair/lmx-dev/kernel-3/tests/pair-corpus.txt "$T/lmx-dev/kernel-3/tests/pair-corpus.txt" || exit 2
cp /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/pair/lmx-dev/kernel-3/tests/pair-refused.lm2 "$T/lmx-dev/kernel-3/tests/pair-refused.lm2" || exit 2
( export LMX_KERNEL_TEST_ROOT="$T"; cd /tmp/k3-coder-haiku-pair-rule/product && timeout 900 ./lmx ) > "$D/run.out" 2> "$D/run.err"
echo "verify run exit $?"
cp "$D/corpus.graph1.txt" "$T/lmx-dev/kernel-3/tests/pair-corpus.txt"
cp "$D/refused.graph1.lm2" "$T/lmx-dev/kernel-3/tests/pair-refused.lm2"
echo "scratch files restored to graph1's"
