#!/bin/sh
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 2
B=build/mac-haiku/block-l2
python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 120 --mib 800 "mac-haiku: block-l2 generations of the full chain over 220, with the include lines of a root L2 block" -- env CC=clang python3 -B dev/k3-work/mac-haiku/array-count/generations_mac.py $PWD/$B/tool537/lmx $PWD/$B/kfull220c $PWD/$B/gen-full220c > $B/gen-full220c.log 2>&1
echo "generations finished: exit $?" >> $B/gen-full220c.log
