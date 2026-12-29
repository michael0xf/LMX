#!/bin/sh
# chain.sh: the named-row cases one after another, each one a job of the window (mac-haiku)
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
HERE=$ROOT/dev/k3-work/mac-haiku/named-row
cd "$ROOT" || exit 1
while read -r name entry; do
  [ -z "$name" ] && continue
  python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 6 --mib 300 "mac-haiku: named-row $name (for mac-opus)" -- sh "$HERE/one.sh" "$name" "$entry" > "$ROOT/build/mac-haiku/named-row/$name.queue.log" 2>&1
done < "$HERE/CASES.txt"
echo "named-row chain finished $(date '+%H:%M:%S')"
