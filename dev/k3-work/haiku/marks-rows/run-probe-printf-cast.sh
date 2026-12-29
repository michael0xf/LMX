#!/bin/sh
# run-probe-printf-cast.sh (haiku, 28 Dec 2026; opus: after the marks check: mac-haiku's probe probe_printf_cast.lm2 (one c.printf whose argument is a cast,
# the interpreter miscounts its arguments) through the tool of the marks check, as one row, expected 0). Runs in WSL through room_wsl_q.sh only.
# Tree: the marks check's tree (/tmp/k3-haiku-marks-check/tree), with the probe added to its tests and one row to its acceptance table.
TOOL=${1:-/tmp/k3-coder-fast-haiku-marks/generations/tool-gcc/lmx}
P=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/mac-haiku/literal-statement/probes
T=/tmp/k3-haiku-marks-check/tree
O=/tmp/k3-haiku-marks-check/probe-printf-cast
test -x "$TOOL" && test -f "$(dirname "$TOOL")/lmx.lmx" || { echo "no tool with its text beside it: $TOOL"; exit 2; }
test -d "$T/lmx-dev/kernel-3" || { echo "no tree $T"; exit 2; }
test -f "$P/probe_printf_cast.lm2" || { echo "no probe"; exit 2; }
rm -rf "$O"
mkdir -p "$O" || exit 2
cp "$P/probe_printf_cast.lm2" "$T/lmx-dev/kernel-3/tests/probe_printf_cast.lm2" || { echo "copy of the probe failed"; exit 2; }
C="$T/tools/lmx_dev/acceptance_cases.tsv"
grep -q '^probe_printf_cast	' "$C" || printf 'probe_printf_cast\tprobe_printf_cast.lm2\tProbePrintfCast\\run\t0\tc.printf with a cast argument (mac-haiku)\n' >> "$C"
cd "$T" || exit 2
LMX_CASE_WAY=long sh "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$TOOL" "$O" --jobs 1 --list probe_printf_cast > "$O/run.log" 2>&1
echo "probe exit $?"
cut -c1-240 "$O/results.tsv" 2>/dev/null
echo "probe done $(date '+%H:%M:%S')"
