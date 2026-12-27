#!/bin/sh
# ix-final.sh (helper, 27 December 2026; opus: the index matrix once more on the final tool, as one command). One room job:
#  1) waits for the final tool /tmp/k3-opus-t226f (lmx.c stands in it), up to an hour;
#  2) makes the 114 programs of the judge: batch 1 (mkix.py, 24) and batch 2 (mkix2.py, 90), with their tables;
#  3) the C road: one acceptance over the 114 rows, six at a time, with the tool;
#  4) the interpreter road: the LM3 runner of the same tool, built from the joint tree (LM3_TREE=1), runs each program as its script; the reply
#     (a number, or words) and the words of stderr are kept per program;
#  5) the reports: WRONG-c.md (the C road), WRONG-interp.md (the interpreter road, by words), and the words of both roads.
# Everything is written under /tmp/k3-coder-final, and the results into index-matrix/final/. The joint tree and the repository are only read.
set -u
J=/tmp/k3-tree-opus-j226
TOOL=/tmp/k3-opus-t226f/lmx
W=/tmp/k3-coder-final
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/index-matrix
OUTD=$D/final
PY=python3

i=0
while [ ! -f /tmp/k3-opus-t226f/lmx.c ] && [ $i -lt 120 ]; do sleep 30; i=$((i+1)); done
if [ ! -f /tmp/k3-opus-t226f/lmx.c ] || [ ! -x "$TOOL" ]; then echo "the final tool is not there after an hour"; exit 2; fi
sleep 60
echo "=== final tool: $(ls -la "$TOOL" | cut -c1-110)"

rm -rf "$W"
mkdir -p "$W/gen1" "$W/gen2" "$W/interp" "$OUTD" || exit 2
$PY -B "$D/mkix.py" "$W/gen1" || { echo "batch 1 not written"; exit 2; }
$PY -B "$D/mkix2.py" "$W/gen2" || { echo "batch 2 not written"; exit 2; }
cp -a "$J" "$W/tree" || { echo "copy failed"; exit 2; }
cp "$W/gen1"/ix_*.lm2 "$W/gen2"/mx_*.lm2 "$W/tree/lmx-dev/kernel-3/tests/" || exit 2
cat "$W/gen1/table.tsv" "$W/gen2/table.tsv" > "$W/table.tsv" || exit 2
{ cat "$D/expect-b1c.tsv"; tail -n +2 "$W/gen2/expect.tsv"; } > "$W/expect-all.tsv" || exit 2
echo "=== programs: batch 1 $(wc -l < "$W/gen1/table.tsv"), batch 2 $(wc -l < "$W/gen2/table.tsv")"

cd "$W/tree" || exit 2
echo "=== C road: acceptance of the rows, six at a time"
LMX_CASE_WAY=short timeout 7200 sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$W/tree" "$TOOL" "$W/out" --jobs 6 --table "$W/table.tsv" > "$W/acceptance.log" 2>&1
echo "C road rc=$?"
cp "$W/out/results.tsv" "$OUTD/results-c.tsv" && echo "results copied"
$PY -B "$D/words.py" "$W/out" "$OUTD/words-c.tsv" || echo "words of the C road not written"

echo "=== interpreter road: the LM3 runner of the final tool"
LM3_SOURCES=$J LM3_TREE=1 timeout 3600 sh "$J/tools/lm3/build.sh" "$TOOL" "$W/lm3" > "$W/build.log" 2>&1
echo "runner build rc=$?"
if [ ! -x "$W/lm3" ]; then echo "no runner: the interpreter road is not run"; exit 2; fi
: > "$W/interp.tsv"
for f in "$W/gen1"/ix_*.lm2 "$W/gen2"/mx_*.lm2; do
    n=$(basename "$f" .lm2)
    printf '%s\n' "$f" | timeout 120 "$W/lm3" > "$W/interp/$n.out" 2> "$W/interp/$n.err"
    rc=$?
    reply=$(head -n 1 "$W/interp/$n.out" | tr -d '\r')
    words=$(tr -d '\r' < "$W/interp/$n.err" | sed 's/timeout: the monitored command dumped core//' | tr '\n' ' ' | tr -s ' ' | cut -c1-200)
    printf '%s\t%s\t%s\t%s\n' "$n" "$reply" "$rc" "$words" >> "$W/interp.tsv"
done
cp "$W/interp.tsv" "$OUTD/interp.tsv" && echo "interpreter rows copied: $(wc -l < "$OUTD/interp.tsv")"

echo "=== reports"
$PY -B "$D/report2.py" "$OUTD/results-c.tsv" "$W/expect-all.tsv" "$OUTD/WRONG-c.md" "$OUTD/words-c.tsv"
$PY -B "$D/report-interp.py" "$D/expect-b1c.tsv,$W/gen2/expect.tsv" "$OUTD/interp.tsv" "$OUTD/WRONG-interp.md"
echo "=== done"
