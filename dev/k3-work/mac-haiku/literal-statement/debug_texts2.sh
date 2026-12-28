#!/bin/sh
# debug_texts2.sh (mac-haiku, 28 December 2026): the second print for opus: the native texts (declarations and methods) that the reader reads after the
# methods, for root_text_last, on the build-only overlay (build/mac-haiku/mine-debug, which holds a copy of translator.lm2 with two prints). Nothing here is shared.
set -u
REPO=$(pwd)
R=$REPO/build/mac-haiku/root-base
cd "$R" && MINE=../mine-debug sh dev/k3-work/mac/mac_generations.sh ../gen-debug2 > ../gen-debug2.log 2>&1
echo "generations exit: $?"
cd "$R" && sh dev/k3-work/mac/mac_acceptance.sh ../gen-debug2 ../acc-debug2 --jobs 1 root_text_last > ../acc-debug2.log 2>&1
echo "acceptance exit: $?"
