#!/bin/sh
# run_elements.sh (mac-haiku, 27 December 2026): the element matrix on the released kernel 225, both roads, through the memory window.
# Rows: build/mac-haiku/array-element-228/ROWS.tsv (copied to dev/k3-work/mac-haiku/array-element-228/ROWS.tsv when read).
# Run from the repository root: sh dev/k3-work/mac-haiku/array-element-228/run_elements.sh
set -u
mkdir -p build/mac-haiku/array-element-228
python3 -B dev/k3-work/mac-haiku/array-element-228/run_elements.py build/mac-haiku/k225-pristine build/mac-haiku/tool225/lmx build/mac-haiku/lm3-runner > build/mac-haiku/array-element-228/ROWS.tsv 2> build/mac-haiku/array-element-228/rows.log
echo "rows exit $?"
echo "all done"
