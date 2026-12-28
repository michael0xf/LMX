#!/bin/sh
# Slice B step 1 over 6a9eb0ed1 (kernel 228): coder's filled and its conversion, `const:` inputs, then the letter's call by the row.
# coder's apply_rowcall is in 228 already. Run from the root of the checkout: sh dev/k3-work/mac/letter-row/over228.sh TREE
set -eu
T=${1:?the tree that holds lmx-dev/kernel-3}
python3 -I dev/k3-work/coder/apply_filled.py "$T"
python3 -I dev/k3-work/coder/apply_convert.py "$T"
python3 -I dev/k3-work/mac/letter-row/apply_const.py "$T"
python3 -I dev/k3-work/mac/letter-row/apply.py "$T/lmx-dev/kernel-3/kernel"
