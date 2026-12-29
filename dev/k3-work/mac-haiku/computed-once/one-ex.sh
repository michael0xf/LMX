#!/bin/bash
# one-ex.sh NAME ENTRY: one computed-once program on examples' tool build/examples/e234d/lmx1 with the tree mh49 (a clone of f49)
# by row232.sh; the prepare step uses the same tool (mac-haiku, 30 December 2026)
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
W=$ROOT/build/texts/mc
TOOL=$ROOT/build/examples/e234d/lmx1
OUT=$ROOT/build/mac-haiku/examples-e234d/rows
mkdir -p "$OUT"
cd "$ROOT"
rc=0
ROW_NAME=ex LMX_PREPARE_TOOL=$TOOL sh "$W/row232.sh" "$TOOL" "$W/mh49" "$1" "$1.lm2" "$2" 90 > "$OUT/$1.txt" 2>&1 || rc=$?
echo "runner exit $rc" >> "$OUT/$1.txt"
