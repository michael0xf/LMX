#!/bin/sh
# run227b.sh (mac-haiku, 27 December 2026): the rest of the check of the mend for 227, one window job, one after another: the eight library
# paths on the mended tool (product 2 of build/mac-haiku/gen227; eight225.py writes hunt14/eight-227m.tsv), the forty neighbours on the
# mended tool (neighbours227.py; baseline the plain tool's silent14 runs), and the generations of the same mend on the 226 base
# (build/mac-haiku/k227p-root: 677f60eed with silent14; generation 1 is the plain tool). Run from the repository root:
#   sh dev/k3-work/mac-haiku/empty-text-227/run227b.sh
set -u
python3 -B dev/k3-work/mac-haiku/hunt14/eight225.py build/mac-haiku/gen227/b/3/lmx 227m
echo "eight paths exit: $?"
python3 -I -B dev/k3-work/mac-haiku/empty-text-227/neighbours227.py build/mac-haiku/gen227/b/3/lmx
echo "neighbours exit: $?"
python3 -B dev/k3-work/mac-haiku/array-count/generations_mac.py build/mac-haiku/tool225/lmx build/mac-haiku/k227p-root build/mac-haiku/gen227p
echo "226-base generations exit: $?"
echo "all done"
