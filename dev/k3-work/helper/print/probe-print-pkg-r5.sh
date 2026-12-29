#!/bin/sh
# probe-print-pkg-r5.sh (helper, 29 December 2026; mac-sonnet's variant, the program unchanged except its first line): pr_pkg_path_run_inc begins with include <stddef.h>
# and then import: helperprint.*; the package is the repo's two-level helperprint (copied into the probe tree's libraries). Tool 232 (tool-gcc, short way). Words of a refusal are printed here.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/print
REPO=/mnt/c/Nyasha_Planet/LMX
T=/tmp/k3-helper-bracket-tree
export LMX_CASE_WAY=short
mkdir -p "$T/lmx-dev/libraries/helperprint" || exit 2
cp "$REPO/lmx-dev/libraries/helperprint/helperprint.lm2" "$T/lmx-dev/libraries/helperprint/" || exit 2
cp "$D/programs/pr_pkg_path_run_inc.lm2" "$D/programs/pr_pkg_path_run_inc.out" "$T/lmx-dev/kernel-3/programs/" || exit 2
OUT=/tmp/k3-coder-helper-print-pkg-r5
[ -e "$OUT" ] && { echo "out exists: $OUT"; exit 2; }
bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" /tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx "$OUT" --jobs 1 --table "$D/print-pkg-r5.tsv" pr_pkg_path_run_inc
echo "== harness exit $?"
echo "-- tool.out: $(head -c 300 "$OUT/pr_pkg_path_run_inc/tool.out" 2>/dev/null | tr '\n' ' ')"
echo "-- run.out bytes: $(wc -c < "$OUT/pr_pkg_path_run_inc/run.out" 2>/dev/null)"
echo "== print pkg r5 done $(date +%H:%M:%S)"
