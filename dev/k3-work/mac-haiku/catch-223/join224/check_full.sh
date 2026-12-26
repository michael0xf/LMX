#!/bin/sh
# check_full.sh (mac-haiku, 26 December 2026): the generations over the join 224 base as opus laid it: the whole kernel-3 of b194e2387
# with the join's kernel files over it (base-root), unpatched; then the same with item 7 v5 and group v4 (both-root). Generation 1 is
# the tool of 223 (opus, 26 December). One memory-window job.
set -u
GEN=dev/k3-work/mac-haiku/array-count/generations_mac.py
CCW=$PWD/dev/k3-work/mac-haiku/block-l2/cc_o1.sh
TOOL=build/mac-haiku/base223/seedout/1/lmx
F=build/mac-haiku/join224-full
env CC="$CCW" python3 -B "$GEN" "$TOOL" "$F/base-root" "$F/base-gen" > "$F/base-gen.log" 2>&1
echo "unpatched 224 (full): $(grep -h 'GENERATIONS\|REFUSED' "$F/base-gen.log" | tail -n 1)"
env CC="$CCW" python3 -B "$GEN" "$TOOL" "$F/both-root" "$F/both-gen" > "$F/both-gen.log" 2>&1
echo "patched 224 (full): $(grep -h 'GENERATIONS\|REFUSED' "$F/both-gen.log" | tail -n 1)"
