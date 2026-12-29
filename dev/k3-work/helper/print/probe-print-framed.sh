#!/bin/sh
# probe-print-framed.sh (helper, 29 December 2026; the framed rule of tool.lm2 lines 924-935): the package helperprint (repo, two-level) as the Structure of its name, the program reaches HelperPrint through the path helperprint\HelperPrint\print(42). Tool 232 (tool-gcc, short way). Words of a refusal are printed here.
# the one case pr_pkg_framed_path (entry Probe\run, note packages: helperprint;) runs on tool 232 through the repo's harness. Words of a refusal are printed here.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/print
REPO=/mnt/c/Nyasha_Planet/LMX
T=/tmp/k3-helper-bracket-tree
export LMX_CASE_WAY=short
mkdir -p "$T/lmx-dev/libraries/helperprint" || exit 2
cp "$REPO/lmx-dev/libraries/helperprint/helperprint.lm2" "$T/lmx-dev/libraries/helperprint/" || exit 2
cp "$D/programs/pr_pkg_framed_path.lm2" "$D/programs/pr_pkg_framed_path.out" "$T/lmx-dev/kernel-3/programs/" || exit 2
OUT=/tmp/k3-coder-helper-print-framed
[ -e "$OUT" ] && { echo "out exists: $OUT"; exit 2; }
bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" /tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx "$OUT" --jobs 1 --table "$D/print-framed.tsv" pr_pkg_framed_path
echo "== harness exit $?"
echo "-- tool.out: $(head -c 300 "$OUT/pr_pkg_framed_path/tool.out" 2>/dev/null | tr '\n' ' ')"
echo "-- run.out bytes: $(wc -c < "$OUT/pr_pkg_framed_path/run.out" 2>/dev/null)"
echo "== print framed done $(date +%H:%M:%S)"
