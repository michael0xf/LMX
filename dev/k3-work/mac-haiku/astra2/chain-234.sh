#!/bin/bash
# chain-234.sh: pkt 71 on mac's tool r2x with the tree f54 (mac-haiku, 30 December 2026): the rows (455, the three judge rows among them),
# the turn check, the idle count against the 233M tool, mac-opus's three rows and the CPU check. One step after another, one window job each
# (two places for the rows, one for the rest). Neither r2x nor f54 is changed: the generation folder is a clone. Progress: build/mac-haiku/astra2/steps.txt
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
A=$ROOT/dev/k3-work/mac-haiku/astra2
S=/private/tmp/claude-501/s/431164140249/scratchpad/astra2
TOOL=$ROOT/build/texts/mc/r2x/lmx
TREE=$ROOT/build/texts/mc/f54
BEFORE=$ROOT/build/mac/t233m/3/lmx
G=$S/gen
LOG=$ROOT/build/mac-haiku/astra2
mkdir -p "$LOG" "$S"
cd "$ROOT" || exit 1
say() { echo "$1 $(date '+%H:%M:%S')" >> "$LOG/steps.txt"; }
step() {
  n=$1; j=$2; m=$3; mb=$4; shift 4
  rc=0
  python3 -B dev/k3-work/texts/window/window.py run --jobs "$j" --minutes "$m" --mib "$mb" "mac-haiku: Astra 234 $n (mac's r2x and f54)" -- "$@" > "$LOG/$n.log" 2>&1 || rc=$?
  say "$n exit $rc"
}
say "chain started"
rm -rf "$G"; mkdir -p "$G/3"
cp -c "$TOOL" "$G/3/lmx" && cp -c "$TOOL.build" "$G/3/lmx.build" && cp -cR "$TREE" "$G/sources" || { say "gen folder failed"; exit 1; }
for f in each_over_turn.lm2 leap_over_run.lm2 idle_l11.lm2; do cp "$ROOT/dev/k3-work/texts/collect-turns/tests/$f" "$G/sources/tests/"; done
say "gen folder ready"
step rows 2 90 600 env LMX_CASE_WAY=short sh dev/k3-work/mac/mac_acceptance.sh "$G" "$S/rows-out" --jobs 2 --table "$S/table-234.tsv"
step turns 1 20 500 bash "$A/run-turns2.sh" "$TOOL"
step idle 1 15 400 bash "$A/run-idle3.sh" "$TOOL" "$BEFORE"
step judge 1 20 400 sh -c "bash $A/run-judge2.sh $TOOL $G/sources each_over_turn each_over_turn.lm2 EachOverTurn.run; bash $A/run-judge2.sh $TOOL $G/sources leap_over_run leap_over_run.lm2 LeapOverRun.run; bash $A/run-judge2.sh $TOOL $G/sources idle_l11 idle_l11.lm2 IdleLarge.run"
step cpu 1 15 300 bash "$A/run-cpu2.sh" "$TOOL"
say "chain done"
