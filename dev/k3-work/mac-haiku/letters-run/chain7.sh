#!/bin/sh
# chain7.sh (mac-haiku, 28 December 2026): after the seventh generation (queued in the window), the letter rows on it, one window job.
# Log: build/mac-haiku/chain7.log.
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 1
G=build/mac-haiku/letters-gen-overlay7
W="python3 -I dev/k3-work/texts/window/window.py run"
echo "waiting for the seventh generation: $(date '+%H:%M:%S')"
while ! grep -q '^window: over' $G.log 2>/dev/null; do sleep 60; done
grep -q 'GENERATIONS EQUAL' $G.log || { echo "the seventh generation is not equal; the chain stops"; exit 3; }
echo "=== letter rows: $(date '+%H:%M:%S')"
$W --jobs 2 --minutes 120 --mib 900 "mac-haiku: letter rows of 231, seventh round, on the seventh generation (both roads)" -- sh dev/k3-work/mac-haiku/letters-run/run-letters7.sh > build/mac-haiku/letters-run7.log 2>&1
echo "=== chain7 done: $(date '+%H:%M:%S')"
