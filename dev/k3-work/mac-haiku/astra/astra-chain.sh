#!/bin/bash
# astra-chain.sh: pkt 71 for mac, its steps one after another, one job of mine at a time in the window; stops at the first failed step
# (mac-haiku, 30 December 2026). Progress: build/mac-haiku/astra/steps.txt.
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
A=$ROOT/dev/k3-work/mac-haiku/astra
W=/private/tmp/claude-501/s/431164140249/scratchpad/astra
LOG=$ROOT/build/mac-haiku/astra
mkdir -p "$LOG"
cd "$ROOT" || exit 1
. "$A/shims.sh"
say() { echo "$1 $(date '+%H:%M:%S')" >> "$LOG/steps.txt"; }
step() {
  n=$1; j=$2; m=$3; mb=$4; shift 4
  rc=0
  python3 -B dev/k3-work/texts/window/window.py run --jobs "$j" --minutes "$m" --mib "$mb" "mac-haiku: Astra pkt 71 $n (for mac)" -- "$@" > "$LOG/$n.log" 2>&1 || rc=$?
  say "$n exit $rc"
  if [ "$rc" != 0 ]; then say "stopped at $n"; exit 1; fi
}
while kill -0 13036 2>/dev/null; do sleep 30; done
say "prepare finished"
rm -rf "$W/build" "$W/gen" "$W/rows-out"
step build 1 40 800 bash "$A/run-build.sh"
if cmp -s "$W/build/two/lmx" "$W/build/three/lmx" && cmp -s "$W/build/two/lmx.c" "$W/build/three/lmx.c" && cmp -s "$W/build/two/lmx.lmx" "$W/build/three/lmx.lmx" && cmp -s "$W/build/two/lmx.build" "$W/build/three/lmx.build"; then say "generations two and three equal"; else say "generations two and three DIFFER"; fi
mkdir -p "$W/gen/3" && cp -c "$W/build/three/lmx" "$W/gen/3/lmx" && cp -c "$W/build/three/lmx.build" "$W/gen/3/lmx.build" && cp -cR "$W/work/tree/lmx-dev/kernel-3" "$W/gen/sources" || { say "gen folders failed"; exit 1; }
python3 -B "$A/make-table.py" "$W" > "$LOG/table.txt" 2>&1
step rows 2 90 1200 env LMX_CASE_WAY=short sh dev/k3-work/mac/mac_acceptance.sh "$W/gen" "$W/rows-out" --jobs 2 --table "$W/table.tsv"
step turns 1 20 500 bash "$A/run-turns.sh"
step idle-count 1 15 400 bash "$A/run-idle-count.sh"
step judge 1 20 400 sh -c "bash $A/run-judge.sh each_over_turn each_over_turn.lm2 EachOverTurn.run; bash $A/run-judge.sh leap_over_run leap_over_run.lm2 LeapOverRun.run; bash $A/run-judge.sh idle_l11 idle_l11.lm2 IdleLarge.run"
step cpu 1 15 300 bash "$A/run-cpu.sh"
say "astra chain done"
