#!/bin/bash
# chain.sh: the 25-row package (mac-opus's acceptance form), the immutable table (mac-haiku, with book_21), and then the Astra steps on the final 234 tree (mac-haiku, 2 January 2027).
# Tool: build/mac-haiku/astra-234/gen/3/lmx, a copy of build/texts/r234 (C fcbb5128cb8d124c). One window job; steps in build/mac-haiku/astra-234/steps.txt.
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
A=$ROOT/dev/k3-work/mac-haiku/astra2
F=$ROOT/dev/k3-work/mac-haiku/astra-234
L=$ROOT/build/mac-haiku/astra-234
T=$L/gen/3/lmx
SRC=$L/gen/sources
W=$ROOT/dev/k3-work/texts/window/window.py
C=$ROOT/dev/k3-work/texts/collect-turns/tests
mkdir -p "$L"
cd "$ROOT" || exit 1
say() { echo "$1 $(date '+%H:%M:%S')" >> "$L/steps.txt"; }
say "chain started"
python3 -B - "$ROOT" "$L" <<'PY'
import pathlib, shutil, sys
root, L = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
rows = [l.split('\t') for l in (root/'dev/k3-work/mac-haiku/old-missing/ACCEPTANCE-ROWS.tsv').read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]
tests = L/'gen/sources/tests'; tests.mkdir(parents=True, exist_ok=True)
out = []
for f in rows:
    folder, name, file, entry, exp, note = (f + [''] * 6)[:6]
    base = pathlib.Path(file).name
    shutil.copy(root/'dev/k3-work/mac-haiku/old-missing/programs'/base, tests/base)
    out.append('\t'.join([name, base, entry, exp, note]))
(L/'package-table.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('package rows', len(out))
PY
env LMX_CASE_PREPARE=old LMX_CASE_WAY=short sh dev/k3-work/mac/mac_acceptance.sh "$L/gen" "$L/package-out" --jobs 1 --table "$L/package-table.tsv" > "$L/package.log" 2>&1
say "package exit $?"
python3 -B - "$ROOT" "$L" <<'PY'
import pathlib, shutil, sys
root, L = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
T = root/'dev/k3-work/mac-haiku/immutable-code-rows'
rows = [l.split('\t') for l in (T/'ROWS.tsv').read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]
tests = L/'gen/sources/tests'
out = []
for f in rows:
    case, file, entry, exp, note = (f + [''] * 5)[:5]
    shutil.copy(T/'programs'/file, tests/file)
    out.append('\t'.join([case, file, entry, exp, note]))
(L/'imm-table.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('immutable rows', len(out))
PY
env LMX_CASE_PREPARE=old LMX_CASE_WAY=short sh dev/k3-work/mac/mac_acceptance.sh "$L/gen" "$L/imm-out" --jobs 1 --table "$L/imm-table.tsv" > "$L/imm.log" 2>&1
say "immutable exit $?"
bash "$A/run-turns2.sh" "$T" > "$L/turns.out" 2>&1; say "turns exit $?"
bash "$A/instr-idle.sh" "$T" astra234-final > "$L/idle.out" 2>&1; say "idle exit $?"
cp -c "$C/each_over_turn.lm2" "$C/leap_over_run.lm2" "$C/idle_l11.lm2" "$SRC/tests/"
bash "$A/run-judge2.sh" "$T" "$SRC" each_over_turn each_over_turn.lm2 EachOverTurn.run > "$L/judge-each.out" 2>&1; say "judge each exit $?"
bash "$A/run-judge2.sh" "$T" "$SRC" leap_over_run leap_over_run.lm2 LeapOverRun.run > "$L/judge-leap.out" 2>&1; say "judge leap exit $?"
bash "$A/run-judge2.sh" "$T" "$SRC" idle_l11 idle_l11.lm2 IdleLarge.run > "$L/judge-idle.out" 2>&1; say "judge idle exit $?"
bash "$A/run-judge2.sh" "$T" "$SRC" leap_final leap_over_run.lm2 LeapOverRun.run > "$L/leap.out" 2>&1; say "leap exit $?"
python3 -B "$W" list > "$L/window-before-cpu.txt" 2>&1
bash "$A/run-cpu2.sh" "$T" > "$L/cpu.out" 2>&1; say "cpu exit $?"
python3 -B "$W" list > "$L/window-after-cpu.txt" 2>&1
say "chain done"
