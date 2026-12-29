#!/bin/bash
# one-imm.sh NAME ENTRY: one row of the immutable-in-CODE section 1 on the l3 tool with a copy of f50 (mh52), by row232.sh with LMX_CASE_WAY=short
# (mac-sonnet's command; mac-haiku, 30 December 2026)
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
W=$ROOT/build/texts/mc
OUT=$ROOT/build/mac-haiku/immutable-code-rows/rows
mkdir -p "$OUT"
cd "$ROOT"
rc=0
LMX_CASE_WAY=short ROW_NAME=imm sh "$W/row232.sh" "$W/l3/lmx" "$W/mh52" "$1" "../programs/$1.lm2" "$2" 60 > "$OUT/$1.txt" 2>&1 || rc=$?
echo "runner exit $rc" >> "$OUT/$1.txt"
