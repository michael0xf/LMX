#!/bin/sh
# name-table-231-build.sh (helper, 28 December 2026; my four tests of the name table, on the frozen 231 tree, commit 9f23cd46, as fifth asked): the tree of
# `git archive 9f23cd46 lmx-dev/kernel-3 tools` in /tmp; apply_table.py (the module of the dense tables) and then apply_names.py (the names) on the kernel
# folder, from fifth's folder dev/k3-work/fifth/name-table; then my tests and my rows; the acceptance with fifth's tool (FIFTH_TOOL, given in the environment,
# not in the repository). ARCHIVE is the tar of the git archive, given in the environment. The out folder is /tmp/k3-coder-helper-nametable231.
# Through tools/lmx_dev/room_wsl.sh only.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
MOD=$REPO/dev/k3-work/fifth/name-table
HERE=$REPO/dev/k3-work/helper/name-table
T=/tmp/k3-helper-nametable231/tree
OUT=/tmp/k3-coder-helper-nametable231
TOOL=${FIFTH_TOOL:?set FIFTH_TOOL to the tool of the build of fifth inside WSL}
: "${ARCHIVE:?set ARCHIVE to the tar of git archive 9f23cd46 lmx-dev/kernel-3 tools}"
rm -rf /tmp/k3-helper-nametable231 "$OUT"
mkdir -p "$T" || exit 2
tar -x -f "$ARCHIVE" -C "$T" || exit 2
ln -s "$REPO/third_party" "$T/third_party" || exit 2
echo "== apply_table.py (the module of the dense tables) to the kernel folder of 231"
python3 -I "$MOD/apply_table.py" "$T/lmx-dev/kernel-3/kernel" || exit 2
echo "== apply_names.py (the names) to the kernel folder"
python3 -I "$MOD/apply_names.py" "$T/lmx-dev/kernel-3/kernel" || exit 2
echo "== my tests and my rows"
cp "$HERE"/tests/*.lm2 "$T/lmx-dev/kernel-3/tests/" || exit 2
cp "$HERE/rows.tsv" "$T/rows.tsv" || exit 2
cd "$T" || exit 2
echo "== acceptance with fifth's tool $TOOL"
LMX_CASE_WAY=short bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 1 --table "$T/rows.tsv"
echo "acceptance exit $?"
echo "== results"
cat "$OUT/results.tsv" 2>/dev/null
echo "== done"
