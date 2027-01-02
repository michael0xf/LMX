#!/bin/bash
# probes.sh (mac-haiku, 2 January 2027): one window job with three probes, sequential; steps in build/mac-haiku/probes/steps.txt.
#  1. coder's shift probe (8 programs) on the kernel of main (build/mac-haiku/shift-probe/main/gen);
#  2. the migrated ca_turns row (migrate.pl, entry Count\start) on the final 234 tool (build/mac-haiku/astra-234/gen);
#  3. the idle counts of idle_l11 with eleven boundaries and with one, on the final 234 tool.
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
P=$ROOT/dev/k3-work/mac-haiku
B=$ROOT/build/mac-haiku/probes
MAIN=$ROOT/build/mac-haiku/shift-probe/main/gen
T234=$ROOT/build/mac-haiku/astra-234/gen
mkdir -p "$B"
cd "$ROOT" || exit 1
say() { echo "$1 $(date '+%H:%M:%S')" >> "$B/steps.txt"; }
say "probes started"
if [ ! -f "$MAIN/3/lmx" ]; then say "shift skipped: no kernel of main"; else
  python3 -B -c "import pathlib,shutil; [shutil.copy(f, '$MAIN/sources/tests/'+f.name) for f in pathlib.Path('$P/shift-probe/programs').glob('*.lm2')]"
  cp "$P/shift-probe/ROWS.tsv" "$B/shift-table.tsv"
  env LMX_CASE_PREPARE=old LMX_CASE_WAY=long sh dev/k3-work/mac/mac_acceptance.sh "$MAIN" "$B/shift-out" --jobs 1 --table "$B/shift-table.tsv" > "$B/shift.log" 2>&1
  say "shift exit $?"
fi
cp "$P/ca-turns-migrated/ca_turns.lm2" "$T234/sources/tests/ca_turns_mig.lm2"
printf 'ca_turns_mig\tca_turns_mig.lm2\tAcceptanceLaunch\\start\t60\tmigrated with migrate.pl (entry Count\\start), AcceptanceRelay form\n' > "$B/ca-table.tsv"
env LMX_CASE_PREPARE=old LMX_CASE_WAY=short sh dev/k3-work/mac/mac_acceptance.sh "$T234" "$B/ca-out" --jobs 1 --table "$B/ca-table.tsv" > "$B/ca.log" 2>&1
say "ca exit $?"
bash "$P/probes/instr-file.sh" "$T234/3/lmx" "$P/probes/idle/idle_l11.lm2" A11
bash "$P/probes/instr-file.sh" "$T234/3/lmx" "$P/probes/idle/idle_l11_one.lm2" A1
say "idle done"
say "probes done"
