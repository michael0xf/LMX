#!/bin/bash
# one-mod.sh NAME ENTRY: one program of the two-modifiers table on the k3 tool with a copy of f49 (mh50), by row232.sh with LMX_CASE_WAY=short
# (mac-sonnet's command; mac-haiku, 30 December 2026)
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
W=$ROOT/build/texts/mc
OUT=$ROOT/build/mac-haiku/two-modifiers/rows
mkdir -p "$OUT"
cd "$ROOT"
rc=0
LMX_CASE_WAY=short ROW_NAME=mod sh "$W/row232.sh" "$W/k3/lmx" "$W/mh50" "$1" "../programs/$1.lm2" "$2" 60 > "$OUT/$1.txt" 2>&1 || rc=$?
echo "runner exit $rc" >> "$OUT/$1.txt"
