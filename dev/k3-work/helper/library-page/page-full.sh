#!/bin/sh
# page-full.sh (helper, 28 December 2026; opus's order): the whole table of the library road, 228 probes, each calling its method BY NAME through the
# library (library_probes.py make --bare), on the clean 230 tree with the 230 tool, and on the 230 + fx tree with the bridge tool. The same acceptance
# script (apply_acceptance.py of the bridge) in both trees. Run through tools/lmx_dev/room_wsl.sh only.
set -u
P=/tmp/k3-helper-probes
T0=/tmp/k3-helper-bridge-0
T1=/tmp/k3-helper-bridge-1
BRIDGE_TOOL=/tmp/k3-coder-fast-h230fx/generations/b/3/lmx
TOOL230=/home/mtk/k3-tool/lmx
O0=/tmp/k3-coder-helper-page-t0
O1=/tmp/k3-coder-helper-page-t1
rm -rf "$O0" "$O1"
cd "$T0" || exit 2
LMX_CASE_WAY=short bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T0" "$TOOL230" "$O0" --jobs 2 --table "$P/t0/table.tsv" > "$P/page-t0.log" 2>&1
echo "t0 (230 alone, tool 230): acceptance exit $?"
cd "$T1" || exit 2
LMX_CASE_WAY=short bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T1" "$BRIDGE_TOOL" "$O1" --jobs 2 --table "$P/t1/table.tsv" > "$P/page-t1.log" 2>&1
echo "t1 (230 + fx, bridge tool): acceptance exit $?"
echo "== done"
