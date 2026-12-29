#!/bin/bash
# cbo-queue.sh: the computed-once rows on examples' tool e234d/lmx1 (their request), one job at a time, after the release queue
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
A=$ROOT/dev/k3-work/mac-haiku
OUT=$ROOT/build/mac-haiku/examples-e234d/rows
cd "$ROOT" || exit 1
while kill -0 20761 2>/dev/null; do sleep 60; done
mkdir -p "$OUT"
echo "computed-once queue started $(date '+%H:%M:%S')" >> "$OUT/queue.txt"
while read -r n e; do
  [ -n "$n" ] || continue
  if [ -f "$OUT/$n.txt" ] && grep -q 'runner exit' "$OUT/$n.txt"; then continue; fi
  rc=0
  python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 6 --mib 300 "mac-haiku: computed-once $n on examples' e234d (for examples)" -- sh "$A/computed-once/one-ex.sh" "$n" "$e" > "$OUT/$n.queue.log" 2>&1 || rc=$?
  echo "$n exit $rc $(date '+%H:%M:%S')" >> "$OUT/queue.txt"
done < "$A/computed-once/CASES-on-examples-tool.txt"
echo "computed-once queue done $(date '+%H:%M:%S')" >> "$OUT/queue.txt"
