#!/bin/bash
# rows-234d.sh: the rows step of chain-234, fourth attempt (mac-haiku, 30 December 2026). The generation folder now also holds lmx.c and lmx.lmx
# beside the tool, as mac-numbers' generation folders do. Output goes to a fresh folder; the script stops if that folder already exists.
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
S=/private/tmp/claude-501/s/431164140249/scratchpad/astra2
LOG=$ROOT/build/mac-haiku/astra2
cd "$ROOT" || exit 1
mkdir -p "$LOG"
cp -c build/texts/mc/r2x/lmx.c "$S/gen/3/lmx.c" && cp -c build/texts/mc/r2x/lmx.lmx "$S/gen/3/lmx.lmx" || { echo "copy failed $(date '+%H:%M:%S')" >> "$LOG/steps.txt"; exit 1; }
if [ -e "$S/rows-out-3" ]; then echo "rows-out-3 exists, stopped $(date '+%H:%M:%S')" >> "$LOG/steps.txt"; exit 2; fi
rc=0
python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 120 --mib 600 "mac-haiku: Astra 234 rows (fourth attempt, lmx.c and lmx.lmx beside the tool)" -- env LMX_CASE_PREPARE=old LMX_CASE_WAY=short sh dev/k3-work/mac/mac_acceptance.sh "$S/gen" "$S/rows-out-3" --jobs 1 --table "$S/table-234.tsv" > "$LOG/rows3.log" 2>&1 || rc=$?
echo "rows3 exit $rc $(date '+%H:%M:%S')" >> "$LOG/steps.txt"
