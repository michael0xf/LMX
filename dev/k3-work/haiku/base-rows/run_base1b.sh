#!/bin/sh
# run_base1b.sh (haiku, 2 January 2027): the two base1b rows with the book's expectations (rows.tsv: compiled road refused with exit 11 and the words of DECISIONS.md:899;
# letter road 126) on the released tool. They run in my copy of the base tree (/tmp/k3-haiku-base-tree, the tests folder of speed's base rows): only its two base1b files are
# replaced by the ones of this folder. Output: /tmp/k3-coder-haiku-base1b-rel2 (new) and its rows file /tmp/k3-haiku-base1b-rows.tsv.
set -u
HERE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/base-rows
T=/tmp/k3-haiku-base-tree
TOOL=/home/mtk/k3-tool/lmx
OUT=/tmp/k3-coder-haiku-base1b-rel2
ROWS=/tmp/k3-haiku-base1b-rows.tsv
[ -d "$T/lmx-dev/kernel-3/tests" ] || { echo "no base tree: stop"; exit 3; }
[ -x "$TOOL" ] || { echo "no released tool: stop"; exit 3; }
[ -e "$OUT" ] && { echo "exists $OUT: stop"; exit 4; }
cp "$HERE/base1b_run.lm2" "$HERE/base1b_letter.lm2" "$T/lmx-dev/kernel-3/tests/" || exit 5
grep '^base1b_' "$HERE/rows.tsv" > "$ROWS" || exit 6
echo "rows: $(wc -l < "$ROWS")"
LMX_CASE_WAY=short timeout 3000 bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$TOOL" "$OUT" --table "$ROWS" --jobs 1
echo "base1b rel2 exit $? at $(date +%H:%M:%S)"
echo "run_base1b end"
