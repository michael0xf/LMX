#!/bin/sh
# gen_occ3.sh (mac-haiku, 26 December 2026): the generations of the third item-10 kernel (34ffc4039 with apply_occ3.py, part 2), generation 1 = the tool of 223.
set -u
GEN=dev/k3-work/mac-haiku/array-count/generations_mac.py
CCW=$PWD/dev/k3-work/mac-haiku/block-l2/cc_o1.sh
TOOL=build/mac-haiku/base223/seedout/1/lmx
R=build/mac-haiku/item10-occ3-root
O=build/mac-haiku/item10-occ3-gen
rm -rf "$O"
env CC="$CCW" python3 -B "$GEN" "$TOOL" "$R" "$O" > "$O.log" 2>&1
echo "item 10 kernel v3, generations: $(grep -h 'GENERATIONS\|REFUSED' "$O.log" | tail -n 1)"
