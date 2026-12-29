#!/bin/sh
# fact-chain.sh: the checks of the 233 facts, after the release tables of mac are over, one place at a time through the window (mac-haiku)
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
F=$ROOT/dev/k3-work/mac-haiku/kernel-facts
cd "$ROOT" || exit 1
while python3 -B dev/k3-work/texts/window/window.py list 2>/dev/null | grep -q 'URGENT 233 RELEASE'; do sleep 60; done
while read -r name entry; do
  [ -z "$name" ] && continue
  python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 6 --mib 300 "mac-haiku: 233 fact $name (for mac-opus)" -- sh "$ROOT/dev/k3-work/mac-haiku/named-row/one.sh" "$name" "$entry" > "$ROOT/build/mac-haiku/kernel-facts-$name.queue.log" 2>&1
done < "$F/CASES.txt"
echo "fact-chain finished $(date '+%H:%M:%S')"
