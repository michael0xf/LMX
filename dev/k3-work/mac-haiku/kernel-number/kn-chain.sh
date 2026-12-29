#!/bin/sh
# kn-chain.sh: waits for the named-row chain (pid 65804), then runs the check of DECISIONS.md:713 on both roads, one job at a time through the window
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
HERE=$ROOT/dev/k3-work/mac-haiku
cd "$ROOT" || exit 1
while kill -0 65804 2>/dev/null; do sleep 30; done
python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 6 --mib 300 "mac-haiku: kernel-number check bind_below (DECISIONS 713)" -- sh "$HERE/named-row/one.sh" bind_below 'Probe\run' > "$ROOT/build/mac-haiku/kernel-number-q1.log" 2>&1
python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 6 --mib 300 "mac-haiku: kernel-number check bind_below letter (DECISIONS 713)" -- sh "$HERE/named-row/one.sh" bind_below_letter - > "$ROOT/build/mac-haiku/kernel-number-q2.log" 2>&1
echo "kn-chain finished $(date '+%H:%M:%S')"
