#!/bin/sh
# fifth-run.sh (helper, 28 December 2026; fifth's request: two rows with the words of today on the inner-mix tool). A minimal tree of our own: the
# kernel folder and tools copied from fifth's tree (read only), third_party as a link to it (read only), the three programs of this folder in
# kernel-3/programs. The tool is fifth's (/tmp/k3-coder-fifth-inner/b/3/lmx). LMX_KEEP=0. Through tools/lmx_dev/room_wsl.sh only.
set -u
SRC=/tmp/k3-fifth-inner
T=/tmp/k3-helper-fifth-tree
OUT=/tmp/k3-coder-helper-fifthinner
TOOL=/tmp/k3-coder-fifth-inner/b/3/lmx
HERE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/fifth-inner
[ -x "$TOOL" ] || { echo "no tool $TOOL"; exit 2; }
[ -d "$SRC/lmx-dev/kernel-3" ] || { echo "no tree $SRC"; exit 2; }
rm -rf "$T" "$OUT"
mkdir -p "$T/lmx-dev" || exit 2
cp -r "$SRC/lmx-dev/kernel-3" "$T/lmx-dev/" || exit 2
cp -r "$SRC/tools" "$T/" || exit 2
ln -s "$SRC/third_party" "$T/third_party" || exit 2
mkdir -p "$T/lmx-dev/kernel-3/programs"
cp "$HERE"/programs/*.lm2 "$T/lmx-dev/kernel-3/programs/" || exit 2
echo "tree: $(ls "$T/lmx-dev/kernel-3/programs" | grep -c '^fifth_') fifth programs in kernel-3/programs"
cd "$T" || exit 2
LMX_KEEP=0 bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 1 --table "$HERE/rows.tsv"
echo "acceptance exit $?"
echo "== results"
cat "$OUT/results.tsv" 2>/dev/null | cut -c1-400
echo "== done"
