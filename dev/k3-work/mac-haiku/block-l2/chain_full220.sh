#!/bin/sh
# after the seed tool of 537f4dfe81 has compiled, the generations of the full chain over 220 start through the window
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 2
B=build/mac-haiku/block-l2
until grep -q '^window: over' $B/tool537.compile.log 2>/dev/null; do sleep 15; done
if [ ! -f $B/tool537/lmx ]; then echo "tool537 not built" > $B/gen-full220.log; exit 3; fi
python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 120 --mib 800 "mac-haiku: block-l2 generations of the full chain over 220 (nested-rows, field-call of 537f4dfe81, then the L2 patch)" -- env CC=clang python3 -B dev/k3-work/mac-haiku/array-count/generations_mac.py $PWD/$B/tool537/lmx $PWD/$B/kfull220 $PWD/$B/gen-full220 > $B/gen-full220.log 2>&1
echo "generations finished: exit $?" >> $B/gen-full220.log
