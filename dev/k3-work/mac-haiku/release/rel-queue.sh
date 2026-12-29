#!/bin/bash
# rel-queue.sh: the 233 fact checks (12 cases) and the named-row cases (26) on the release tool, one job of mine at a time,
# after the Astra chain has ended (mac's order: Astra, facts, named-row). Progress: build/mac-haiku/release-233/rows/queue.txt
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
A=$ROOT/dev/k3-work/mac-haiku
OUT=$ROOT/build/mac-haiku/release-233/rows
cd "$ROOT" || exit 1
while kill -0 19861 2>/dev/null; do sleep 60; done
mkdir -p "$OUT"
echo "queue started $(date '+%H:%M:%S')" >> "$OUT/queue.txt"
run() {
  name=$1; entry=$2; label=$3
  if [ -f "$OUT/$name.txt" ] && grep -q 'runner exit' "$OUT/$name.txt"; then return 0; fi
  rc=0
  python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 6 --mib 300 "mac-haiku: $label" -- sh "$A/release/one-rel.sh" "$name" "$entry" > "$OUT/$name.queue.log" 2>&1 || rc=$?
  echo "$name exit $rc $(date '+%H:%M:%S')" >> "$OUT/queue.txt"
}
while read -r n e; do [ -n "$n" ] && run "$n" "$e" "release 233 fact $n (for mac-opus)"; done < "$A/kernel-facts/CASES.txt"
while read -r n e; do [ -n "$n" ] && run "$n" "$e" "release 233 named-row $n (for mac-opus)"; done < "$A/named-row/CASES.txt"
echo "queue done $(date '+%H:%M:%S')" >> "$OUT/queue.txt"
