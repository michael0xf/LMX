#!/bin/bash
# intern-part1.sh: mac-sonnet's intern-find on the 233M kernel: the copy of mac's tree, their apply.py, three generations, the table of
# intern-find/rows.txt and the run through the window, one job at a time (mac-haiku, 30 December 2026). Progress: build/mac-haiku/intern/steps.txt
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
A=$ROOT/dev/k3-work/mac-haiku/intern
I=/private/tmp/claude-501/s/431164140249/scratchpad/intern
T233=/private/tmp/claude-501/s/090774407979/scratchpad/t233m
LOG=$ROOT/build/mac-haiku/intern
mkdir -p "$LOG"
cd "$ROOT" || exit 1
while kill -0 25803 2>/dev/null; do sleep 60; done
say() { echo "$1 $(date '+%H:%M:%S')" >> "$LOG/steps.txt"; }
step() {
  n=$1; j=$2; m=$3; mb=$4; shift 4
  rc=0
  python3 -B dev/k3-work/texts/window/window.py run --jobs "$j" --minutes "$m" --mib "$mb" "mac-haiku: intern-find $n (for mac-sonnet)" -- "$@" > "$LOG/$n.log" 2>&1 || rc=$?
  say "$n exit $rc"
  if [ "$rc" != 0 ]; then say "stopped at $n"; exit 1; fi
}
say "intern-find starts"
rm -rf "$I"; mkdir -p "$I/tree"
cp -cR "$T233/lmx-dev/kernel-3" "$I/tree/kernel-3" || { say "copy failed"; exit 1; }
python3 -B dev/k3-work/mac-sonnet/intern-find/apply.py "$I/tree/kernel-3/kernel" > "$LOG/apply.txt" 2>&1 || { say "apply failed"; exit 1; }
say "patched: $(tail -n 1 "$LOG/apply.txt")"
step gens 1 45 800 bash "$A/intern/run-gens.sh"
say "generations checked: $(cat "$LOG/gens.log" 2>/dev/null | tr '\n' ' ')"
mkdir -p "$I/gen/3" && cp -c "$I/three/lmx" "$I/gen/3/lmx" && cp -c "$I/three/lmx.build" "$I/gen/3/lmx.build" && cp -cR "$I/tree/kernel-3" "$I/gen/sources" || { say "gen folders failed"; exit 1; }
python3 -B "$A/intern/make-intern-table.py" "$I" > "$LOG/table.txt" 2>&1 || { say "table failed"; exit 1; }
rm -rf "$I/rows-out"
step rows 2 120 1200 env LMX_CASE_WAY=short sh dev/k3-work/mac/mac_acceptance.sh "$I/gen" "$I/rows-out" --jobs 2 --table "$I/table.tsv"
say "intern-find rows done"
