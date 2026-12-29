#!/bin/sh
# probe-print-pkg-r6.sh (helper, 29 December 2026; mac-sonnet's package fallback): the package helperprint with include <stddef.h> first and import: @layout under
# HelperPrintBody (pkg-variant/helperprint.lm2 in this folder), placed into the probe tree's libraries in place of the repo copy; the program is the unchanged
# pr_pkg_path_run.lm2 (entry Probe\run, note packages: helperprint;) on tool 232 (tool-gcc, short way). Words of a refusal are printed here.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/print
T=/tmp/k3-helper-bracket-tree
export LMX_CASE_WAY=short
mkdir -p "$T/lmx-dev/libraries/helperprint" || exit 2
cp "$D/pkg-variant/helperprint.lm2" "$T/lmx-dev/libraries/helperprint/helperprint.lm2" || exit 2
cp "$D/programs/pr_pkg_path_run.lm2" "$D/programs/pr_pkg_path_run.out" "$T/lmx-dev/kernel-3/programs/" || exit 2
OUT=/tmp/k3-coder-helper-print-pkg-r6
[ -e "$OUT" ] && { echo "out exists: $OUT"; exit 2; }
bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" /tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx "$OUT" --jobs 1 --table "$D/print-pkg-r2.tsv" pr_pkg_path_run
echo "== harness exit $?"
echo "-- tool.out: $(head -c 300 "$OUT/pr_pkg_path_run/tool.out" 2>/dev/null | tr '\n' ' ')"
echo "-- run.out bytes: $(wc -c < "$OUT/pr_pkg_path_run/run.out" 2>/dev/null)"
echo "== print pkg r6 done $(date +%H:%M:%S)"
