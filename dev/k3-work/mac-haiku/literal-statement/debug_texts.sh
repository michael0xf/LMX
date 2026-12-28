#!/bin/sh
# debug_texts.sh (mac-haiku, 28 December 2026): one job for opus's print. The generations of the debug overlay (build/mac-haiku/mine-debug: my three
# files and a copy of translator.lm2 with one c.printf of the two texts before they are read back), then the acceptance of two cases on that tool:
# root_text_last and names_space. The texts are in each case's tool.out and tool.err. Nothing here is shared: the debug copy stays in build/.
set -u
REPO=$(pwd)
R=$REPO/build/mac-haiku/root-base
cd "$R" && MINE=../mine-debug sh dev/k3-work/mac/mac_generations.sh ../gen-debug > ../gen-debug.log 2>&1
echo "generations exit: $?"
cd "$R" && sh dev/k3-work/mac/mac_acceptance.sh ../gen-debug ../acc-debug --jobs 1 root_text_last names_space > ../acc-debug.log 2>&1
echo "acceptance exit: $?"
