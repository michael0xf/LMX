#!/bin/sh
# run_steps.sh (mac-haiku, 27 December 2026): the step-by-name matrix on kernel 227b, both roads, through the memory window.
# Needs build/mac-haiku/k227b-copy (a copy of build/texts/mc/k227b), build/mac-haiku/tool-n4/lmx (a copy of build/texts/mc/n4/lmx
# with its companions) and build/mac-haiku/lm3-runner-227b. Rows: build/mac-haiku/step-by-name-227/ROWS.tsv.
# Run from the repository root: sh dev/k3-work/mac-haiku/step-by-name-227/run_steps.sh
set -u
mkdir -p build/mac-haiku/step-by-name-227
python3 -B dev/k3-work/mac-haiku/step-by-name-227/run_steps.py build/mac-haiku/k227b-copy build/mac-haiku/tool-n4/lmx build/mac-haiku/lm3-runner-227b > build/mac-haiku/step-by-name-227/ROWS.tsv 2> build/mac-haiku/step-by-name-227/rows.log
echo "rows exit $?"
echo "all done"
