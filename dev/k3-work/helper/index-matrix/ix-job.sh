#!/bin/sh
# ix-job.sh GENDIR (helper, 27 December 2026; opus's index matrix): one room job. A copy of the joint tree of 226 in /tmp (the joint tree is only read),
# the programs of mkix.py written into the copy's tests with their table, and one acceptance run by the tool /tmp/k3-opus-t226b, six at a time.
# Output in /tmp/k3-coder-ix; results.tsv is copied into this folder as results-<GENDIR name>.tsv.
set -u
J=/tmp/k3-tree-opus-j226
TOOL=${TOOL:-/tmp/k3-opus-t226c/lmx}
BATCH=${BATCH:-b1c}
W=/tmp/k3-coder-ix
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/index-matrix
GEN=${1:-$W/gen}
rm -rf "$W"
mkdir -p "$W" "$GEN" || exit 2
cp -a "$J" "$W/tree" || { echo "copy failed"; exit 2; }
python3 -B "$D/mkix.py" "$GEN" || { echo "programs not written"; exit 2; }
cp "$GEN"/ix_*.lm2 "$W/tree/lmx-dev/kernel-3/tests/" || exit 2
cp "$GEN/table.tsv" "$W/table.tsv" || exit 2
cd "$W/tree" || exit 2
LMX_CASE_WAY=short timeout 7200 sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$W/tree" "$TOOL" "$W/out" --jobs 6 --table "$W/table.tsv" > "$W/acceptance.log" 2>&1
echo "acceptance rc=$?"
cp "$W/out/results.tsv" "$D/results-$BATCH.tsv" 2>/dev/null && echo "results copied to $D/results-$BATCH.tsv"
echo "=== result lines: $(grep -c . "$W/out/results.tsv" 2>/dev/null)"
tail -n 8 "$W/acceptance.log" | cut -c1-240
echo "=== done"
