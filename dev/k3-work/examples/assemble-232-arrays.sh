#!/bin/sh
# The base of the two parts of 232 (opus, 28 December): the final 231 (build/mac/final5/sources, C 4428bd932a7302d9), mac-numbers' five slices, then
# array-deref-operand (`u@`) and array-product-depth (`.(d)[*]`) with their programs.
#   sh dev/k3-work/examples/assemble-232-arrays.sh TREE      (from the root of the checkout; TREE must not exist, under build/<agent>/)
# The kernel of the result is TREE/lmx-dev/kernel-3; the rows of the two parts are their ROWS.tsv.
set -e
mkdir -p "$1/lmx-dev"
cp -R build/mac/final5/sources "$1/lmx-dev/kernel-3"
for p in slicefixed sliceflat slicerow slicestore sliceops; do
    python3 -B -I dev/k3-work/mac-numbers/$p/apply.py "$1"
done
for p in array-deref-operand array-product-depth; do
    python3 -B -I dev/k3-work/examples/$p/apply.py "$1/lmx-dev/kernel-3/kernel"
    cp dev/k3-work/examples/$p/programs/*.lm2 "$1/lmx-dev/kernel-3/programs/"
done
echo "ASSEMBLED $1"
