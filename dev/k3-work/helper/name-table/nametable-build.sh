#!/bin/sh
# nametable-build.sh (helper, 28 December 2026; for fifth's name-table module, on main at 5539150f5). The four tests of this folder run through the
# acceptance of the 231 tree of commit 9f23cd46 with apply_table.py applied (the module row_table.lm2 and the journal field); the 230 tool
# (/home/mtk/k3-tool/lmx) compiles the module together with each test. ARCHIVE is the tar of `git archive 9f23cd46 lmx-dev/kernel-3 tools`, passed in
# the environment. The tree is made in /tmp; the output goes to /tmp/k3-coder-helper-nametable. Through tools/lmx_dev/room_wsl.sh only.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
MOD=$REPO/dev/k3-work/fifth/name-table
HERE=$REPO/dev/k3-work/helper/name-table
T=/tmp/k3-helper-nametable/tree
OUT=/tmp/k3-coder-helper-nametable
TOOL=/home/mtk/k3-tool/lmx
: "${ARCHIVE:?set ARCHIVE to the tar of git archive 9f23cd46 lmx-dev/kernel-3 tools}"
rm -rf /tmp/k3-helper-nametable "$OUT"
mkdir -p "$T" || exit 2
tar -x -f "$ARCHIVE" -C "$T" || exit 2
ln -s "$REPO/third_party" "$T/third_party" || exit 2
echo "== the module and the journal, applied by apply_table.py to the kernel folder of the 231 tree"
python3 -I "$MOD/apply_table.py" "$T/lmx-dev/kernel-3/kernel" || exit 2
echo "KernelTableJournal lines in layout.lm2: $(grep -c 'KernelTableJournal' "$T/lmx-dev/kernel-3/kernel/layout.lm2")"
echo "== the tests and their table"
cp "$HERE"/tests/*.lm2 "$T/lmx-dev/kernel-3/tests/" || exit 2
cp "$HERE/rows.tsv" "$T/rows.tsv" || exit 2
cd "$T" || exit 2
echo "== acceptance, the 230 tool"
LMX_CASE_WAY=short bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 1 --table "$T/rows.tsv"
echo "acceptance exit $?"
echo "== results"
cat "$OUT/results.tsv" 2>/dev/null
echo "== done"
