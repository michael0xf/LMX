#!/bin/sh
# check_mac_opus_gen1.sh (mac-haiku, 26 December 2026): generations 2 and 3 over the join 224 sources of mac-opus (build/texts/mc/k224, copied),
# with generation 1 = his tool (t224p1/lmx, copied): unpatched first, then with item 7 v5 and group v4. One memory-window job.
set -u
GEN=dev/k3-work/mac-haiku/array-count/generations_mac.py
CCW=$PWD/dev/k3-work/mac-haiku/block-l2/cc_o1.sh
TOOL=build/mac-haiku/gen1-224-from-mac-opus/lmx
K=build/mac-haiku/k224-from-mac-opus
B=build/mac-haiku/k224-both
O=build/mac-haiku/k224-gen1
rm -rf $B; cp -R $K $B
python3 -B dev/k3-work/mac-haiku/catch-223/apply_raise5.py $B/kernel > /dev/null && python3 -B dev/k3-work/mac-haiku/catch-223/group/apply_group4.py $B/kernel > /dev/null || { echo "the patches do not apply on k224"; exit 3; }
env CC="$CCW" python3 -B "$GEN" "$TOOL" "$K" "$O/unpatched" > "$O-unpatched.log" 2>&1
echo "k224, generation 1 by mac-opus, unpatched: $(grep -h 'GENERATIONS\|REFUSED' "$O-unpatched.log" | tail -n 1)"
env CC="$CCW" python3 -B "$GEN" "$TOOL" "$B" "$O/both" > "$O-both.log" 2>&1
echo "k224, generation 1 by mac-opus, with both patches: $(grep -h 'GENERATIONS\|REFUSED' "$O-both.log" | tail -n 1)"
