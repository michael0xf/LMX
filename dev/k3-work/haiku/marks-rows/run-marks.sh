#!/bin/sh
# run-marks.sh (haiku, 28 Dec 2026; opus: the marks rows on both roads, against a given tool). Runs in WSL through room_wsl_q.sh only.
# Tree: the v3 scratch tree (join229 with apply_decl_value.py and apply_written_value.py v3), copied to /tmp/k3-haiku-marks/tree, plus the seven programs
# and the gives file of this folder, and their rows (mrk_rows.tsv, and mrk_gives on the gives road). No generations: the acceptance of the given tool
# (default: the gcc build of generation 3 of the v3 run). One job at a time (--jobs 1).
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/uncalled/wv3
M=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/marks-rows
TOOL=${1:-/tmp/k3-coder-fast-haiku-written3/generations/tool-gcc/lmx}
D=/tmp/k3-haiku-marks
T=$D/tree
OUT=/tmp/k3-coder-marks
rm -rf "$D" "$OUT"
mkdir -p "$T" || exit 2
test -x "$TOOL" && test -f "$(dirname "$TOOL")/lmx.lmx" || { echo "no tool with its text beside it: $TOOL"; exit 2; }
for d in lmx-dev tools seed third_party; do
    cp -r "$S/$d" "$T/" || { echo "copy of $d failed"; exit 2; }
done
mkdir -p "$T/lmx-dev/kernel-3/tests" || exit 2
cp "$M"/mrk_*.lm2 "$T/lmx-dev/kernel-3/tests/" || { echo "copy of the programs failed"; exit 2; }
C="$T/tools/lmx_dev/acceptance_cases.tsv"
[ "$(tail -c1 "$C" | wc -l)" = 0 ] && printf '\n' >> "$C"
cat "$M/mrk_rows.tsv" >> "$C"
printf 'mrk_gives\tmrk_gives.lm2\tMrkRows\\run\t77\tthe same seven by gives\n' >> "$C"
NAMES="$(cut -f1 "$M/mrk_rows.tsv" | tr '\n' ' ') mrk_gives"
cd "$T" || exit 2
LMX_CASE_WAY=long sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 1 --list $NAMES > "$D/run.log" 2>&1
echo "marks run exit $?"
cut -c1-200 "$OUT/results.tsv" 2>/dev/null
echo "marks done $(date '+%H:%M:%S')"
