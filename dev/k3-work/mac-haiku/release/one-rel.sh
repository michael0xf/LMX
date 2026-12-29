#!/bin/bash
# one-rel.sh NAME ENTRY: one program of mac-haiku's sets on the release tool of commit d17032612 (build/mac-haiku/release-233/lmx),
# with the programs of mh47/tests, by row232.sh; the prepare step uses the same release tool (mac-haiku, 30 December 2026).
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
W=$ROOT/build/texts/mc
REL=$ROOT/build/mac-haiku/release-233/lmx
OUT=$ROOT/build/mac-haiku/release-233/rows
mkdir -p "$OUT"
cd "$ROOT"
rc=0
ROW_NAME=rel LMX_PREPARE_TOOL=$REL sh "$W/row232.sh" "$REL" "$W/mh47" "$1" "$1.lm2" "$2" 90 > "$OUT/$1.txt" 2>&1 || rc=$?
echo "runner exit $rc" >> "$OUT/$1.txt"
C="$W/w/rel_$1/o/lmx.c"
if [ -f "$C" ]; then grep -n 'Xs' "$C" | head -n 4 >> "$OUT/$1.txt"; fi
