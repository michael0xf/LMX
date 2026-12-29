#!/bin/sh
# run-mix-and-pair.sh (haiku, 28 Dec 2026; opus: after the marks check is green: the four checks of Mix with the new tool, then the text written and
# read again equal (the pair row, with the seven marks programs added as sources). Runs in WSL through room_wsl_q.sh only.
# Tree: /tmp/k3-haiku-marks-check/tree (the marks check's copy, with docs/com.mtk.map added from the scratch base).
# The tool: the gcc build of generation 3 of the marks check (default), or the first argument.
TOOL=${1:-/tmp/k3-coder-fast-haiku-marks/generations/tool-gcc/lmx}
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/uncalled/marks_run
M=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/marks-rows
T=/tmp/k3-haiku-marks-check/tree
O=/tmp/k3-haiku-marks-check/mix
test -x "$TOOL" && test -f "$(dirname "$TOOL")/lmx.lmx" || { echo "no tool with its text beside it: $TOOL"; exit 2; }
test -d "$T/lmx-dev/kernel-3" || { echo "no tree $T"; exit 2; }
rm -rf "$O"
mkdir -p "$O" || exit 2
rm -rf "$T/docs"
cp -r "$S/docs" "$T/" || { echo "copy of docs failed"; exit 2; }
cd "$T" || exit 2
for c in text forms storage pages; do
    sh "$T/docs/com.mtk.map/validation/native/check_$c.sh" "$TOOL" > "$O/check_$c.log" 2>&1
    echo "check_$c exit $? (log $O/check_$c.log)"
done
# the round trip: the pair row with the marks programs added to the source list (the 96 square forms and the 17 printer sources stay)
cat "$M/marks_pair_sources.txt" >> "$T/lmx-dev/kernel-3/tests/pair-sources.txt" || { echo "adding the sources failed"; exit 2; }
LMX_CASE_WAY=long sh "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$TOOL" "$O/pair" --jobs 1 --list pair > "$O/pair.run.log" 2>&1
echo "pair exit $?"
cut -c1-220 "$O/pair/results.tsv" 2>/dev/null
echo "mix and pair done $(date '+%H:%M:%S')"
