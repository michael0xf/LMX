#!/bin/sh
# The generations of kernel 222 with the three parts (width part one, width part two, else after L2) in one chain. From the repository root.
set -eu
R=/private/tmp/claude-501/s/431164140249/scratchpad/k222-gen
W="python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 120 --mib 500"
$W "mac-haiku: 222 with the three parts: generations" -- env CC="$PWD/dev/k3-work/mac-haiku/block-l2/cc_o1.sh" python3 -B dev/k3-work/mac-haiku/array-count/generations_mac.py build/mac-haiku/k222/tool/lmx "$R/lmx-dev/kernel-3" build/mac-haiku/k222/gen
echo "k222 generations exit: $?"
