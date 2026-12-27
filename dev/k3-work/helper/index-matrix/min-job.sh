#!/bin/sh
# min-job.sh PROGRAMS (helper, 27 December 2026; opus's index matrix, the minimal reproductions): one room job for a folder of programs named min_*.lm2
# with its table.tsv, on the 226c tool, six at a time. A copy of the joint tree in /tmp (the joint tree is only read). Output in /tmp/k3-coder-min;
# results.tsv and words.tsv are written into the folder PROGRAMS.
set -u
J=/tmp/k3-tree-opus-j226
TOOL=${TOOL:-/tmp/k3-opus-t226c/lmx}
SRC=$1
W=/tmp/k3-coder-min
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/index-matrix
rm -rf "$W"
mkdir -p "$W" || exit 2
cp -a "$J" "$W/tree" || { echo "copy failed"; exit 2; }
cp "$SRC"/min_*.lm2 "$W/tree/lmx-dev/kernel-3/tests/" || exit 2
cp "$SRC/table.tsv" "$W/table.tsv" || exit 2
cd "$W/tree" || exit 2
LMX_CASE_WAY=short timeout 3600 sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$W/tree" "$TOOL" "$W/out" --jobs 6 --table "$W/table.tsv" > "$W/acceptance.log" 2>&1
echo "acceptance rc=$?"
cp "$W/out/results.tsv" "$SRC/results.tsv" && echo "results copied to $SRC/results.tsv"
python3 -B "$D/words.py" "$W/out" "$SRC/words.tsv" && echo "words copied to $SRC/words.tsv"
echo "=== result lines: $(grep -c . "$W/out/results.tsv" 2>/dev/null)"
echo "=== done"
