#!/bin/sh
# cbo-chain.sh: the computed-once rows for examples, after the release tables of mac are over, one place at a time (mac-haiku)
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
C=$ROOT/dev/k3-work/mac-haiku/computed-once
cd "$ROOT" || exit 1
while python3 -B dev/k3-work/texts/window/window.py list 2>/dev/null | grep -q 'URGENT 233 RELEASE'; do sleep 60; done
while read -r name entry; do
  [ -z "$name" ] && continue
  python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 6 --mib 300 "mac-haiku: computed-once $name (for examples)" -- sh "$ROOT/dev/k3-work/mac-haiku/named-row/one.sh" "$name" "$entry" > "$ROOT/build/mac-haiku/computed-once-$name.queue.log" 2>&1
done < "$C/CASES.txt"
echo "cbo-chain finished $(date '+%H:%M:%S')"
