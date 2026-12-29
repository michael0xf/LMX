#!/bin/bash
# imm-queue.sh: the immutable-in-CODE section 1 rows (28 cases, both roads) on the l3 tool, one job at a time, after the intern-find chain (27299), before the two-modifiers queue
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
I=$ROOT/dev/k3-work/mac-haiku/immutable-code-rows
OUT=$ROOT/build/mac-haiku/immutable-code-rows/rows
cd "$ROOT" || exit 1
while kill -0 27299 2>/dev/null; do sleep 60; done
mkdir -p "$OUT"
echo "immutable-code queue started $(date '+%H:%M:%S')" >> "$OUT/queue.txt"
while read -r n e; do
  [ -n "$n" ] || continue
  if [ -f "$OUT/$n.txt" ] && grep -q 'runner exit' "$OUT/$n.txt"; then continue; fi
  rc=0
  python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 3 --mib 300 "mac-haiku: immutable-in-CODE $n (for mac-sonnet, mac-opus)" -- sh "$I/one-imm.sh" "$n" "$e" > "$OUT/$n.queue.log" 2>&1 || rc=$?
  echo "$n exit $rc $(date '+%H:%M:%S')" >> "$OUT/queue.txt"
done < "$I/CASES.txt"
echo "immutable-code queue done $(date '+%H:%M:%S')" >> "$OUT/queue.txt"
