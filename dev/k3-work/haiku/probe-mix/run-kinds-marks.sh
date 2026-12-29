#!/bin/sh
# run-kinds-marks.sh (haiku, 28 Dec 2026; opus: print TYPE and kind of the frame of `value :int 7 {end: red}` by the generation-3 tool of the last marks
# check: the probe_mix kinds road (kinds of the slots of a root group and of the cells of a declaration among them)). Runs through room_wsl_q.sh only.
P=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/probe-mix/probe_mix.lm2
T=/tmp/k3-haiku-marks-check/tree
TOOL=/tmp/k3-coder-fast-haiku-marks/generations/tool-gcc/lmx
O=/tmp/k3-coder-kinds
test -x "$TOOL" && test -f "$(dirname "$TOOL")/lmx.lmx" || { echo "no tool with its text beside it: $TOOL"; exit 2; }
test -d "$T/lmx-dev/kernel-3" || { echo "no tree $T"; exit 2; }
test -f "$P" || { echo "no probe"; exit 2; }
cp "$P" "$T/lmx-dev/kernel-3/tests/probe_kinds.lm2" || { echo "copy of the probe failed"; exit 2; }
C="$T/tools/lmx_dev/acceptance_cases.tsv"
grep -q '^probe_kinds	' "$C" || printf 'probe_kinds\tprobe_kinds.lm2\tProbeMix\\run\t77\tkinds of the frame of value :int 7 {end: red} (haiku)\n' >> "$C"
rm -rf "$O"
cd "$T" || exit 2
LMX_CASE_WAY=long sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$O" --jobs 1 --list probe_kinds > /tmp/k3-kinds-run.log 2>&1
echo "kinds exit $?"
cut -c1-240 "$O/results.tsv" 2>/dev/null
for f in $(find "$O" -name run.out 2>/dev/null | head -n 2); do echo "-- $f"; tr -d '\r' < "$f" | head -n 60 | cut -c1-200; done
echo "kinds done $(date '+%H:%M:%S')"
