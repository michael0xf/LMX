#!/bin/bash
# instr-queue.sh: wait for the Astra chain's cpu step, then the instruction runs of idle_l11 for the 234 tool and the 233M tool, one job each.
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
A=$ROOT/dev/k3-work/mac-haiku/astra2
W=$ROOT/dev/k3-work/texts/window/window.py
cd "$ROOT" || exit 1
until grep -q 'cpu exit' build/mac-haiku/astra2/steps.txt 2>/dev/null; do sleep 60; done
python3 -B "$W" run --jobs 1 --minutes 30 --mib 600 "mac-haiku: idle_l11 instructions, tool 234 (3 runs)" -- bash "$A/instr-idle.sh" build/texts/mc/r2x/lmx t234 > build/mac-haiku/astra2/instr-234.log 2>&1
python3 -B "$W" run --jobs 1 --minutes 30 --mib 600 "mac-haiku: idle_l11 instructions, tool 233M (3 runs)" -- bash "$A/instr-idle.sh" build/mac/t233m/3/lmx t233m > build/mac-haiku/astra2/instr-233.log 2>&1
