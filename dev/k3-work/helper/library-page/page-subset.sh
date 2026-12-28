#!/bin/sh
# page-subset.sh (helper, 28 December 2026; opus's order: the page by the library's road, the same script for both trees). First a subset of four probes
# per tree, to see the rows and their words before the whole table. Run through tools/lmx_dev/room_wsl.sh only.
set -u
GEN=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/library-page/library_probes.py
ACC=/tmp/k3-helper-fxkit/dev/k3-work/mac-sonnet/fxkernel/apply_acceptance.py
T0=/tmp/k3-helper-bridge-0
T1=/tmp/k3-helper-bridge-1
P=/tmp/k3-helper-probes
BRIDGE_TOOL=/tmp/k3-coder-fast-h230fx/generations/b/3/lmx
TOOL230=/home/mtk/k3-tool/lmx
# the acceptance keeps its out folder only under /tmp/k3-coder-* (its rule): the results of this subset go there
O0=/tmp/k3-coder-helper-pagesub-t0
O1=/tmp/k3-coder-helper-pagesub-t1
rm -rf "$P" "$O0" "$O1"
mkdir -p "$P"
echo "== 1. probe programs and their tables"
python3 "$GEN" make "$T0" "$P/t0" --bare
python3 "$GEN" make "$T1" "$P/t1" --packages fx --bare
echo "== 2. the acceptance note reader of the bridge, in both trees (the same script)"
python3 -I "$ACC" "$T0"
python3 -I "$ACC" "$T1"
echo "== 3. subset: four names"
printf '%s\n' kst_000 kst_001 kst_002 kst_003 > "$P/subset.txt"
cd "$T0"
LMX_CASE_WAY=short bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T0" "$TOOL230" "$O0" --jobs 2 --table "$P/t0/table.tsv" $(cat "$P/subset.txt") > "$P/t0-subset.log" 2>&1
echo "t0 (230 alone, tool 230) subset: acceptance exit $?"
cd "$T1"
LMX_CASE_WAY=short bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T1" "$BRIDGE_TOOL" "$O1" --jobs 2 --table "$P/t1/table.tsv" $(cat "$P/subset.txt") > "$P/t1-subset.log" 2>&1
echo "t1 (230 + fx, bridge tool) subset: acceptance exit $?"
echo "== results t0"
cat "$O0/results.tsv" 2>/dev/null | cut -c1-220
echo "== results t1"
cat "$O1/results.tsv" 2>/dev/null | cut -c1-220
echo "== done"
echo "== done"
