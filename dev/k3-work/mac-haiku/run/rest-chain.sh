#!/bin/sh
# opus's order, with the window full: the generations of the width (parts one and two) and of else223 first; then the results that decide
# (the rows, the probes, the seven tests), then the rest (the base rows, helper's run, the servers). From the repository root.
until grep -q 'generations exit' build/mac-haiku/width/gen.log && grep -q 'generations exit' build/mac-haiku/width2-gen.log && grep -q 'generations exit' build/mac-haiku/else223-gen.log; do sleep 120; done
echo "generations done at $(date '+%H:%M:%S')"
W="python3 -B dev/k3-work/texts/window/window.py run --jobs 1"
$W --minutes 10 --mib 500 'mac-haiku: width part one rows, wide 32 and 33, 64 bits' -- sh dev/k3-work/mac-haiku/run/rows-part1.sh
$W --minutes 10 --mib 500 'mac-haiku: width part two rows, 64 bits' -- sh dev/k3-work/mac-haiku/run/rows-part2.sh
$W --minutes 10 --mib 500 'mac-haiku: else after L2 (223): the two probes, 64 bits' -- sh dev/k3-work/mac-haiku/run/probes-223.sh
$W --minutes 30 --mib 600 'mac-haiku: the seven i386 acceptance tests, base product, 64 bits' -- sh dev/k3-work/mac-haiku/run/tests7.sh
$W --minutes 10 --mib 500 'mac-haiku: width rows on the base product, 64 bits' -- sh dev/k3-work/mac-haiku/run/baseline-width-rows.sh
$W --minutes 20 --mib 900 "mac-haiku: helper's width script on generation 3 of kernel 221" -- sh dev/k3-work/mac-haiku/run/helper-plain.sh
sh dev/k3-work/mac-haiku/run/servers-chain.sh
echo "rest done at $(date '+%H:%M:%S')"
