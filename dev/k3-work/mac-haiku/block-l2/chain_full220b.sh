#!/bin/sh
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 2
B=build/mac-haiku/block-l2
until grep -q '^window: over' $B/tool537.compile.log 2>/dev/null; do sleep 15; done
python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 120 --mib 800 "mac-haiku: block-l2 generations of the full chain over 220 (nested-rows, field-call of 537f4dfe81, then the L2 patch, with the include lines of a root L2)" -- env CC=clang python3 -B dev/k3-work/mac-haiku/array-count/generations_mac.py $PWD/$B/tool537/lmx $PWD/$B/kfull220b $PWD/$B/gen-full220b > $B/gen-full220b.log 2>&1
echo "generations finished: exit $?" >> $B/gen-full220b.log
