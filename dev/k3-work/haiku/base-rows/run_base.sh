#!/bin/sh
# run_base.sh (haiku, 2 January 2027): speed's base rows: the eight files of this folder (four cases on two roads) are put into a new copy of the gn234 tree
# (/tmp/k3-haiku-base-tree: its tests folder), and run on two tools: the released /home/mtk/k3-tool/lmx (rel) and hn234 b/3 (hn), NOT the comparing build.
# Results: /tmp/k3-coder-haiku-base-rel and /tmp/k3-coder-haiku-base-hn (new acceptance folders); results.tsv beside this script: tool, case, result as the acceptance wrote it.
set -u
HERE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/base-rows
T=/tmp/k3-haiku-base-tree
[ -e "$T" ] && { echo "exists $T: stop"; exit 3; }
cp -a /tmp/k3-tree-opus-gn234 "$T" || exit 4
for f in "$HERE"/base*_run.lm2 "$HERE"/base*_letter.lm2; do
    cp "$f" "$T/lmx-dev/kernel-3/tests/" || exit 5
done
ROWS=/tmp/k3-haiku-base-rows.tsv
cp "$HERE/rows.tsv" "$ROWS" || exit 5
: > "$HERE/results.tsv"
for pair in "rel /home/mtk/k3-tool/lmx" "hn /tmp/k3-coder-fast-hn234/generations/b/3/lmx"; do
    set -- $pair
    TAG=$1
    TOOL=$2
    OUT=/tmp/k3-coder-haiku-base-$TAG
    [ -e "$OUT" ] && { echo "exists $OUT: stop"; exit 6; }
    timeout 3000 bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$TOOL" "$OUT" --table "$ROWS" --jobs 2 > "/tmp/k3-coder-haiku-base-$TAG.log" 2>&1
    echo "$TAG acceptance exit $? at $(date +%H:%M:%S)"
    for n in base1a_run base1a_letter base1b_run base1b_letter base2_run base2_letter base3_run base3_letter; do
        printf '%s\t%s\t%s\n' "$TAG" "$n" "$(cat "$OUT/$n/result.tsv" 2>/dev/null | tr '\n' ' ' | cut -c1-240)" >> "$HERE/results.tsv"
    done
done
echo "run_base end"
