#!/bin/sh
# run_merge_held.sh (mac-haiku, 27 December 2026): the nine merge-held rows on two kernels, both roads, through the memory window.
#   k225: kernel 225 (build/mac-haiku/k225-pristine), tool build/mac-haiku/tool225/lmx, LM3 runner build/mac-haiku/lm3-runner.
#   k227: 225 with parts of 226 and the owner record: build/texts/mc/k227v (read only; copied to build/mac-haiku/k227copy, removed after),
#         tool build/mac-haiku/tool227/lmx (copy of build/texts/mc/h9/lmx), LM3 runner build/mac-haiku/lm3-runner-227 (its parts from k227v).
# Rows: build/mac-haiku/merge-held/ROWS-k225.tsv and ROWS-k227.tsv. Run from the repository root.
set -u
M=build/mac-haiku/merge-held
mkdir -p $M
python3 -B dev/k3-work/mac-haiku/merge-held/run_merge_held.py build/mac-haiku/k225-pristine build/mac-haiku/tool225/lmx build/mac-haiku/lm3-runner k225 > $M/ROWS-k225.tsv 2> $M/rows-k225.log
echo "k225 rows exit $?"
rm -rf build/mac-haiku/k227copy && cp -R build/texts/mc/k227v build/mac-haiku/k227copy
python3 -B dev/k3-work/mac-haiku/merge-held/run_merge_held.py build/mac-haiku/k227copy build/mac-haiku/tool227/lmx build/mac-haiku/lm3-runner-227 k227 > $M/ROWS-k227.tsv 2> $M/rows-k227.log
echo "k227 rows exit $?"
rm -rf build/mac-haiku/k227copy
echo "all done"
