#!/bin/sh
# ix2-job.sh (helper, 27 December 2026; opus's index matrix, second generator): one room job. A copy of the joint tree of 226 in /tmp (the joint tree
# is only read), the 90 programs of mkix2.py written into the copy's tests with their table, and one acceptance run by the tool /tmp/k3-opus-t226c, six at
# a time. Output in /tmp/k3-coder-mx2; the results and the expectations are copied into this folder as results-<BATCH>.tsv and expect-<BATCH>.tsv.
set -u
J=/tmp/k3-tree-opus-j226
TOOL=${TOOL:-/tmp/k3-opus-t226c/lmx}
BATCH=${BATCH:-mx2c}
W=/tmp/k3-coder-mx2
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/index-matrix
GEN=$W/gen
rm -rf "$W"
mkdir -p "$W" "$GEN" || exit 2
cp -a "$J" "$W/tree" || { echo "copy failed"; exit 2; }
python3 -B "$D/mkix2.py" "$GEN" || { echo "programs not written"; exit 2; }
cp "$GEN"/mx_*.lm2 "$W/tree/lmx-dev/kernel-3/tests/" || exit 2
cp "$GEN/table.tsv" "$W/table.tsv" || exit 2
cd "$W/tree" || exit 2
LMX_CASE_WAY=short timeout 7200 sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$W/tree" "$TOOL" "$W/out" --jobs 6 --table "$W/table.tsv" > "$W/acceptance.log" 2>&1
echo "acceptance rc=$?"
cp "$W/out/results.tsv" "$D/results-$BATCH.tsv" 2>/dev/null && echo "results copied to $D/results-$BATCH.tsv"
cp "$GEN/expect.tsv" "$D/expect-$BATCH.tsv" && echo "expectations copied to $D/expect-$BATCH.tsv"
echo "=== result lines: $(grep -c . "$W/out/results.tsv" 2>/dev/null)"
tail -n 8 "$W/acceptance.log" | cut -c1-240
echo "=== done"
