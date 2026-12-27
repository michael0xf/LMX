#!/bin/sh
# gen_a705p2.sh (mac-haiku, 26 December 2026): the generations of the second item-10 kernel (34ffc4039 with apply_occ2.py), generation 1 = the tool of 223.
set -u
GEN=dev/k3-work/mac-haiku/array-count/generations_mac.py
CCW=$PWD/dev/k3-work/mac-haiku/block-l2/cc_o1.sh
TOOL=build/mac-haiku/base223/seedout/1/lmx
R=build/mac-haiku/a705p2
O=build/mac-haiku/a705p2-gen
rm -rf "$O"
env CC="$CCW" python3 -B "$GEN" "$TOOL" "$R" "$O" > "$O.log" 2>&1
echo "item 10 part 2 over a705e6c4e (apply_occ3, apply_occ4, apply_occ5), kernel, generations: $(grep -h 'GENERATIONS\|REFUSED' "$O.log" | tail -n 1)"
