#!/bin/sh
# run-deep33.sh (haiku, 28 Dec 2026; sonnet's request for the row sljit_int of 230, the level change). A copy of the tree with apply_levels
# (/tmp/k3-tree-opus-t230d: lmx-dev, tools, seed, third_party, html/*.md), apply_deep.py applied to its tests/sljit_int.lm2, then ONE row sljit_int
# through the tool of j230a (generation tool-gcc). Runs through the WSL room (room_wsl.sh) only.
SRC=/tmp/k3-tree-opus-t230d
D=/tmp/k3-haiku-deep33
T=$D/tree
TOOL=/tmp/k3-coder-fast-j230a/generations/tool-gcc/lmx
S=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/deep33
O=/tmp/k3-coder-haiku-deep33/out
test -f "$SRC/lmx-dev/kernel-3/tests/sljit_emit.lm2" && grep -q SljitBreakList "$SRC/lmx-dev/kernel-3/tests/sljit_emit.lm2" || { echo "source tree has no level change: $SRC"; exit 2; }
test -x "$TOOL" && test -f "$(dirname "$TOOL")/lmx.lmx" || { echo "no tool with its text beside it: $TOOL"; exit 2; }
cd /tmp || { echo "no /tmp"; exit 2; }
rm -rf "$D" "$O"
mkdir -p "$T" "$(dirname "$O")" || { echo "mkdir failed"; exit 2; }
# the copy is made with tar: a cp -r of this tree stopped short (docs missing) on 28 December; the entry count is checked after it
(cd "$SRC" && tar cf - .) 2> "$D/tar.err" | (cd "$T" && tar xf - 2>> "$D/tar.err")
n=$(find "$T" | wc -l)
m=$(find "$SRC" | wc -l)
[ "$n" = "$m" ] || { echo "copy incomplete: $n of $m entries"; exit 2; }
echo "copy complete: $n entries"
python3 -I -B "$S/apply_deep.py" "$T" || { echo "apply_deep failed"; exit 3; }
grep -q '^sljit_int	' "$T/tools/lmx_dev/acceptance_cases.tsv" || { echo "no row sljit_int in the table"; exit 2; }
cd "$T" || exit 2
LMX_CASE_WAY=long sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$O" --jobs 1 --list sljit_int > "$(dirname "$O")/run.log" 2>&1
echo "sljit_int exit $?"
cut -c1-240 "$O/results.tsv" 2>/dev/null
echo "run done $(date '+%H:%M:%S')"
