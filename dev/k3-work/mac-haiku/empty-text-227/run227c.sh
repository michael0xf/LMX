#!/bin/sh
# run227c.sh (mac-haiku, 27 December 2026): the whole check of the mend v2 for 227, one window job, one after another, once the generations of
# v2 on the 225 base have ended (build/mac-haiku/gen227, product 2 = b/3/lmx):
#   1. the empty default by both roads on the plain 225 (the baseline, now with the interpreter's refusal words)
#   2. the same on the mended tool (product 2): the fixed extent and the separator, by both roads
#   3. the eight library paths on the mended tool (eight225.py writes hunt14/eight-227m.tsv)
#   4. the forty neighbours on the mended tool (neighbours227.py; baseline the plain tool's silent14 runs)
#   5. the generations of the same mend on the 226 base (build/mac-haiku/k227p-root; generation 1 is the plain tool)
# Run from the repository root:  sh dev/k3-work/mac-haiku/empty-text-227/run227c.sh
set -u
python3 -B dev/k3-work/mac-haiku/empty-text-227/measure_empty.py plain
echo "measure plain exit: $?"
python3 -B dev/k3-work/mac-haiku/empty-text-227/measure_empty.py mended
echo "measure mended exit: $?"
python3 -B dev/k3-work/mac-haiku/hunt14/eight225.py build/mac-haiku/gen227/b/3/lmx 227m
echo "eight paths exit: $?"
python3 -I -B dev/k3-work/mac-haiku/empty-text-227/neighbours227.py build/mac-haiku/gen227/b/3/lmx
echo "neighbours exit: $?"
python3 -B dev/k3-work/mac-haiku/array-count/generations_mac.py build/mac-haiku/tool225/lmx build/mac-haiku/k227p-root build/mac-haiku/gen227p
echo "226-base generations exit: $?"
echo "all done"
