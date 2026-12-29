#!/bin/sh
# serial.sh: every run of mac-haiku in one line, one place of the window at a time: the named-row cases, then the 233 fact checks,
# then the computed-once rows. A run starts only when none of mac-haiku's jobs is in the window. A case is done when its output
# holds the line "runner exit" (one.sh writes it last).
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
N=$ROOT/dev/k3-work/mac-haiku/named-row
F=$ROOT/dev/k3-work/mac-haiku/kernel-facts
C=$ROOT/dev/k3-work/mac-haiku/computed-once
OUT=$ROOT/build/mac-haiku/named-row
cd "$ROOT" || exit 1
mine() { python3 -B dev/k3-work/texts/window/window.py list 2>/dev/null | grep -c 'mac-haiku:'; }
done_case() { [ -f "$OUT/$1.txt" ] && grep -q 'runner exit' "$OUT/$1.txt"; }
run_one() {
  name=$1; entry=$2; label=$3
  while [ "$(mine)" -gt 0 ]; do sleep 20; done
  if done_case "$name"; then return 0; fi
  python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 6 --mib 300 "mac-haiku: $label" -- sh "$N/one.sh" "$name" "$entry" > "$OUT/$name.queue.log" 2>&1
}
while read -r name entry; do [ -n "$name" ] && run_one "$name" "$entry" "named-row $name (for mac-opus)"; done < "$N/CASES.txt"
while read -r name entry; do [ -n "$name" ] && run_one "$name" "$entry" "233 fact $name (for mac-opus)"; done < "$F/CASES.txt"
while read -r name entry; do [ -n "$name" ] && run_one "$name" "$entry" "computed-once $name (for examples)"; done < "$C/CASES.txt"
echo "serial finished $(date '+%H:%M:%S')"
