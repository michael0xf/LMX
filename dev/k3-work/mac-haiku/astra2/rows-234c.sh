#!/bin/bash
# rows-234c.sh: the rows step of chain-234 a third time, into rows-out-2 as mac-numbers runs mac_acceptance, one place (mac-haiku, 30 December 2026).
# The first run of the step stopped at once with "no tool built the preparation program" (exit 2): that variable was missing.
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
S=/private/tmp/claude-501/s/431164140249/scratchpad/astra2
LOG=$ROOT/build/mac-haiku/astra2
cd "$ROOT" || exit 1
mkdir -p "$LOG"
rm -rf "$S/rows-out-2"
rc=0
python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 120 --mib 600 "mac-haiku: Astra 234 rows, again with LMX_CASE_PREPARE=old (mac's r2x and f54)" -- env LMX_CASE_PREPARE=old LMX_CASE_WAY=short sh dev/k3-work/mac/mac_acceptance.sh "$S/gen" "$S/rows-out-2" --jobs 1 --table "$S/table-234.tsv" > "$LOG/rows2.log" 2>&1 || rc=$?
echo "rows2 exit $rc $(date '+%H:%M:%S')" >> "$LOG/steps.txt"
