#!/usr/bin/env bash
# battery-str11 item 2 -- the stage-path literal in the generated C, by family
# (helper, 5 Dec 2026).  Direct reads only, no lock, no build.
set -u
S=/opt/apps/LMX/build2/opus-lw/stage-linux-str11
LIT=/opt/apps/LMX/build2/opus-lw/stage-linux-str11
OUT=/home/mtk/bat11/item2
mkdir -p "$OUT"
: > "$OUT/grep-counts.txt"
for F in rt02/driver.c graph02/graph_trans.c rt01/driver.c tool01/lmxtool.c feh01/l2trans.c feh01/backend.c feh01/l2_libc.c; do
  f=$S/opus-linux-str11-$F
  if [ -f "$f" ]; then
    n=$(grep -cF "$LIT" "$f")
    echo "count $n $F" | tee -a "$OUT/grep-counts.txt"
  else
    echo "MISSING $F" | tee -a "$OUT/grep-counts.txt"
  fi
done
for F in rt02/driver.c rt01/driver.c graph02/graph_trans.c tool01/lmxtool.c feh01/l2trans.c; do
  f=$S/opus-linux-str11-$F
  [ -f "$f" ] || continue
  tag=$(echo "$F" | tr / _)
  grep -o "l2_u[0-9A-Za-z_]*" "$f" | sort | uniq -c | sort -rn > "$OUT/l2u.$tag.txt"
  head -3 "$OUT/l2u.$tag.txt" > "$OUT/l2u.$tag.head.txt"
done
{
  echo "--- rt02 l2_u head (task pattern):"
  grep -o "l2_u[0-9A-F]*" "$S/opus-linux-str11-rt02/driver.c" 2>/dev/null | head -3
  echo "--- rt01 l2_u head (task pattern):"
  grep -o "l2_u[0-9A-F]*" "$S/opus-linux-str11-rt01/driver.c" 2>/dev/null | head -3
} > "$OUT/l2u.taskpattern.txt"
cat "$OUT/l2u.taskpattern.txt"
grep -nF "$LIT" \
  "$S/opus-linux-str11-rt01/driver.c" \
  "$S/opus-linux-str11-tool01/lmxtool.c" \
  "$S/opus-linux-str11-feh01/l2trans.c" \
  > "$OUT/literal-lines.txt" 2>/dev/null
sha256sum \
  "$S/opus-linux-str11-graph02/graph_trans-prod.exe" \
  "$S/opus-linux-str11-tool01/lmxtool-tool.exe" \
  "$S/opus-linux-str11-feh01/l2trans.exe" \
  "$S/opus-linux-str11-feh01/l1trans.exe" \
  "$S/opus-linux-str11-rt02/driver.o" \
  "$S/opus-linux-str11-feh01/l2_libc.o" \
  > "$OUT/stage.sha256" 2>&1
cat "$OUT/stage.sha256"
