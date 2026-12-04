#!/bin/bash
# coder, 4 December 2026. The P0 trees of the same files by two parsers, side by side.
#   bash p0_two_parsers.sh NEW_GRAPH OLD_GRAPH OUT_DIR FILE [FILE ...]
# For every FILE: `NEW_GRAPH 0 entry 0 -- p0 FILE` into OUT_DIR/<name>.new.txt and the same with OLD_GRAPH into
# OUT_DIR/<name>.old.txt; prints the diagnostics of each (the lines that are not tree lines) and whether the trees
# are identical. A file on purpose: no `$var` inline in wsl.exe.
set -u
NEW=$1
OLD=$2
OUT=$3
shift 3
mkdir -p "$OUT"
for f in "$@"; do
  [ -f "$f" ] || continue
  name=$(basename "$f")
  "$NEW" 0 entry 0 -- p0 "$f" > "$OUT/$name.new.txt" 2>&1
  rcn=$?
  "$OLD" 0 entry 0 -- p0 "$f" > "$OUT/$name.old.txt" 2>&1
  rco=$?
  same=DIFFERENT
  cmp -s "$OUT/$name.new.txt" "$OUT/$name.old.txt" && same=identical
  echo "$name: new exit $rcn, old exit $rco, trees $same"
  grep -a -E "error|FAIL" "$OUT/$name.new.txt" | head -n 2 | cut -c1-200
  grep -a -E "error|FAIL" "$OUT/$name.old.txt" | head -n 2 | cut -c1-200
done
