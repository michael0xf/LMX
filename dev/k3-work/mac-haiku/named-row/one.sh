#!/bin/sh
# one.sh NAME ENTRY: one case of the named-row set (mac-haiku, for mac-opus part 1) on the 233 tool j1 with the tree mh47, a clone of f47, by row232.sh
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
W=$ROOT/build/texts/mc
OUT=$ROOT/build/mac-haiku/named-row
mkdir -p "$OUT"
ROW_NAME=nr sh "$W/row232.sh" "$W/j1/lmx" "$W/mh47" "$1" "$1.lm2" "$2" 90 > "$OUT/$1.txt" 2>&1
echo "runner exit $?" >> "$OUT/$1.txt"
C="$W/w/nr_$1/o/lmx.c"
[ -f "$C" ] && grep -n 'Xs' "$C" | head -n 4 >> "$OUT/$1.txt"
