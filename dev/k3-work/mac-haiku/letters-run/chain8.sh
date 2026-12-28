#!/bin/sh
# chain8.sh (mac-haiku, 28 December 2026; mac-opus's order of 16:1x): the neighbour table nb1 on the sixth generation (started by chain6,
# which was stopped before its check232b step), then mac-numbers's check232b after the seventh chain (chain7: the letter rows of the
# seventh generation). Each step is one window job. Log: build/mac-haiku/chain8.log.
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 1
W="python3 -I dev/k3-work/texts/window/window.py run"
echo "waiting for neighbour table nb1: $(date '+%H:%M:%S')"
while ! grep -q '^window: over' build/mac-haiku/nb6-nb1.log 2>/dev/null; do sleep 60; done
echo "nb1 over: $(grep '^=== [0-9]* of' build/mac-haiku/nb6-nb1.log | tail -n 1 | cut -c1-100)"
echo "waiting for chain7: $(date '+%H:%M:%S')"
while pgrep -f '[c]hain7[.]sh' >/dev/null && ! grep -q 'chain7 done' build/mac-haiku/chain7.log 2>/dev/null; do sleep 60; done
echo "=== check232b: $(date '+%H:%M:%S')"
$W --jobs 2 --minutes 40 --mib 900 "mac-haiku: check232b, mac-numbers's slices over the clean 230 (after the seventh-round letter rows)" -- sh dev/k3-work/mac-numbers/check232b.sh build/mac-haiku/check232b > build/mac-haiku/check232b.log 2>&1
echo "=== chain8 done: $(date '+%H:%M:%S')"
