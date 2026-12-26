#!/bin/sh
# check_join224.sh (mac-haiku, 26 December 2026): the landing of my two patches on the join 224 base (34ffc4039): the generations of the
# unpatched base first, then of the base with item 7 and group v4 applied, both by generation 1 of 224 (its own seed). One memory-window job.
set -u
GEN=dev/k3-work/mac-haiku/array-count/generations_mac.py
CCW=$PWD/dev/k3-work/mac-haiku/block-l2/cc_o1.sh
TOOL=build/mac-haiku/join224-seed/1/lmx   # generation 1 of 224: built from the seed of 34ffc4039 with the macOS flags of its lmx.build (the seed of 223 cannot translate 224)
C=build/mac-haiku/join224-check
env CC="$CCW" python3 -B "$GEN" "$TOOL" "$C/base" "$C/base-gen" > "$C/base-gen.log" 2>&1
echo "base 224 unpatched: $(grep -h 'GENERATIONS' "$C/base-gen.log" | tail -n 1)"
env CC="$CCW" python3 -B "$GEN" "$TOOL" "$C/both" "$C/both-gen" > "$C/both-gen.log" 2>&1
echo "base 224 with both patches: $(grep -h 'GENERATIONS' "$C/both-gen.log" | tail -n 1)"
