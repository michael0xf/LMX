#!/bin/sh
# probe-print-pkg-r2.sh (helper, 29 December 2026; mac-sonnet's form, after fx's samples: the import as the first line, the call from a method of the program's own
# group by the full name of the package's group). One case: pr_pkg_path_run (entry Probe\run; the note begins packages: helperprint;). The package is copied from
# the repo's libraries into the probe tree's libraries (the default packages folder of its kernel-3); the program and its empty .out go beside each other into the
# tree's kernel-3/programs. The output check is the repo's harness (the .out: the bytes must be none). The words of a refusal are printed here, verbatim.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/print
REPO=/mnt/c/Nyasha_Planet/LMX
T=/tmp/k3-helper-bracket-tree
export LMX_CASE_WAY=short
mkdir -p "$T/lmx-dev/libraries/helperprint" || exit 2
cp "$REPO/lmx-dev/libraries/helperprint/helperprint.lm2" "$T/lmx-dev/libraries/helperprint/" || exit 2
cp "$D/programs/pr_pkg_path_run.lm2" "$D/programs/pr_pkg_path_run.out" "$T/lmx-dev/kernel-3/programs/" || exit 2
OUT=/tmp/k3-coder-helper-print-pkg-r2
[ -e "$OUT" ] && { echo "out exists: $OUT"; exit 2; }
bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" /tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx "$OUT" --jobs 1 --table "$D/print-pkg-r2.tsv" pr_pkg_path_run
echo "== harness exit $?"
echo "-- tool.out: $(head -c 300 "$OUT/pr_pkg_path_run/tool.out" 2>/dev/null | tr '\n' ' ')"
echo "-- run.out bytes: $(wc -c < "$OUT/pr_pkg_path_run/run.out" 2>/dev/null)"
echo "== print pkg r2 done $(date +%H:%M:%S)"
