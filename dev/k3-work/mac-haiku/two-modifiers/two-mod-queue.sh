#!/bin/bash
# two-mod-queue.sh: the two-modifiers table (96 programs, 24 cases on both roads, read and write), one job at a time, after the immutable-in-CODE queue (its pid 24931), after
# mac-haiku's intern-find chain (mac-sonnet's request, mac-haiku 30 December 2026). Progress: build/mac-haiku/two-modifiers/rows/queue.txt
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
B=$ROOT/dev/k3-work/mac-haiku/two-modifiers
OUT=$ROOT/build/mac-haiku/two-modifiers/rows
cd "$ROOT" || exit 1
while kill -0 24931 2>/dev/null; do sleep 60; done
mkdir -p "$OUT"
echo "two-modifiers queue started $(date '+%H:%M:%S')" >> "$OUT/queue.txt"
while read -r n e; do
  [ -n "$n" ] || continue
  if [ -f "$OUT/$n.txt" ] && grep -q 'runner exit' "$OUT/$n.txt"; then continue; fi
  rc=0
  python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 3 --mib 300 "mac-haiku: two-modifiers $n (for mac-sonnet)" -- sh "$B/one-mod.sh" "$n" "$e" > "$OUT/$n.queue.log" 2>&1 || rc=$?
  echo "$n exit $rc $(date '+%H:%M:%S')" >> "$OUT/queue.txt"
done < "$B/CASES.txt"
echo "two-modifiers queue done $(date '+%H:%M:%S')" >> "$OUT/queue.txt"
