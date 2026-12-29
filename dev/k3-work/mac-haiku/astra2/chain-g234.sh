#!/bin/bash
# chain-g234.sh: mac's Astra checks on the new tree (mac-haiku, 30 December 2026). Tool build/texts/mc/w3/lmx on the copy build/mac-haiku/g234 of tree b234d.
# One window job at a time: turns, the idle_l11 instruction counts for 234 and for 233M (three runs each), mac-opus's judge rows on 234, leap_over_run on 233M,
# cpu, and the rows table last. Progress: build/mac-haiku/astra2/steps.txt (the Monitor watches it). A step's output must not overwrite an older one.
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
A=$ROOT/dev/k3-work/mac-haiku/astra2
S=/private/tmp/claude-501/s/431164140249/scratchpad/astra2
G=$ROOT/build/mac-haiku/g234
T234=$ROOT/build/texts/mc/w3/lmx
T233=$ROOT/build/mac/t233m/3/lmx
LOG=$ROOT/build/mac-haiku/astra2
W=$ROOT/dev/k3-work/texts/window/window.py
mkdir -p "$LOG"
cd "$ROOT" || exit 1
say() { echo "$1 $(date '+%H:%M:%S')" >> "$LOG/steps.txt"; }
step() { n=$1; m=$2; mb=$3; shift 3; rc=0; python3 -B "$W" run --jobs 1 --minutes "$m" --mib "$mb" "mac-haiku: Astra on the new tree (w3, b234d): $n" -- "$@" > "$LOG/g234-$n.log" 2>&1 || rc=$?; say "g234 $n exit $rc"; }
say "g234 chain started"
step turns 20 500 bash "$A/run-turns2.sh" "$T234"
step idle234 30 600 bash "$A/instr-idle.sh" "$T234" g234-t234
step idle233 30 600 bash "$A/instr-idle.sh" "$T233" g234-t233m
step judge 20 400 sh -c "bash $A/run-judge2.sh $T234 $G/sources each_over_turn each_over_turn.lm2 EachOverTurn.run; bash $A/run-judge2.sh $T234 $G/sources leap_over_run leap_over_run.lm2 LeapOverRun.run; bash $A/run-judge2.sh $T234 $G/sources idle_l11 idle_l11.lm2 IdleLarge.run"
step leap233 10 400 bash "$A/run-judge2.sh" "$T233" "$G/sources" leap_over_run_t233m leap_over_run.lm2 LeapOverRun.run
step cpu 15 300 bash "$A/run-cpu2.sh" "$T234"
ROWS=$S/rows-g234-1
if [ -e "$ROWS" ]; then say "g234 rows stopped: $ROWS exists"; say "g234 chain done"; exit 2; fi
step rows 90 600 env LMX_CASE_PREPARE=old LMX_CASE_WAY=short sh "$ROOT/dev/k3-work/mac/mac_acceptance.sh" "$G" "$ROWS" --jobs 1 --table "$S/table-234.tsv"
say "g234 chain done"
