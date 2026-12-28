#!/bin/sh
# chain6.sh (mac-haiku, 28 December 2026): after the sixth generation (queued in the window), the letter rows on it, then the
# neighbour tables nb0 and nb1 on it (my acceptance with the names of build/texts/rows.py, short road), then mac-numbers's
# check232b behind them, as mac-opus asked. Each step is one job of the memory window, run in turn. Log: build/mac-haiku/chain6.log.
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 1
G=build/mac-haiku/letters-gen-overlay6
W="python3 -I dev/k3-work/texts/window/window.py run"
echo "waiting for the sixth generation: $(date '+%H:%M:%S')"
while ! grep -q '^window: over' $G.log 2>/dev/null; do sleep 60; done
grep -q 'GENERATIONS EQUAL' $G.log || { echo "the sixth generation is not equal; the chain stops"; exit 3; }
echo "=== letter rows: $(date '+%H:%M:%S')"
$W --jobs 2 --minutes 120 --mib 900 "mac-haiku: letter rows of 231, sixth round, on the sixth generation (both roads)" -- sh dev/k3-work/mac-haiku/letters-run/run-letters6.sh > build/mac-haiku/letters-run6.log 2>&1
echo "=== neighbours prepared: $(date '+%H:%M:%S')"
python3 -I dev/k3-work/mac-haiku/neighbours/prepare_nb.py $G > build/mac-haiku/nb6-prepare.log 2>&1 || { echo "prepare failed, see build/mac-haiku/nb6-prepare.log"; exit 4; }
for t in nb0 nb1; do
    echo "=== neighbour table $t: $(date '+%H:%M:%S')"
    $W --jobs 2 --minutes 120 --mib 900 "mac-haiku: neighbour table $t on the sixth generation (short road)" -- env LMX_CASE_WAY=short sh dev/k3-work/mac/mac_acceptance.sh $G build/mac-haiku/nb6-$t --table dev/k3-work/mac-haiku/neighbours/$t.tsv --jobs 2 > build/mac-haiku/nb6-$t.log 2>&1
done
echo "=== check232b: $(date '+%H:%M:%S')"
$W --jobs 2 --minutes 40 --mib 900 "mac-haiku: check232b, mac-numbers's slices over the clean 230 (after the letter rows and the neighbours)" -- sh dev/k3-work/mac-numbers/check232b.sh build/mac-haiku/check232b > build/mac-haiku/check232b.log 2>&1
echo "=== chain done: $(date '+%H:%M:%S')"
