#!/bin/sh
# probe-print-pkg.sh (helper, 29 December 2026; opus's experiment): the bare name and the group path of a method of a package of its own (helperprint, beside fx,
# lmx-dev/libraries/helperprint). The three programs go into the probe tree beside the tests; the package goes into the tree's libraries (the default packages folder
# of its kernel-3). print-pkg.tsv runs them on 232 (tool-gcc, short way); the first bytes of each case's tool.out are printed here, verbatim.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/print
REPO=/mnt/c/Nyasha_Planet/LMX
T=/tmp/k3-helper-bracket-tree
export LMX_CASE_WAY=short
mkdir -p "$T/lmx-dev/libraries/helperprint" || exit 2
cp "$REPO/lmx-dev/libraries/helperprint/helperprint.lm2" "$T/lmx-dev/libraries/helperprint/" || exit 2
cp "$D"/programs/pr_pkg_bare_root.lm2 "$D"/programs/pr_pkg_bare_run.lm2 "$D"/programs/pr_pkg_path_root.lm2 "$T/lmx-dev/kernel-3/programs/" || exit 2
OUT=/tmp/k3-coder-helper-print-pkg-r1
[ -e "$OUT" ] && { echo "out exists: $OUT"; exit 2; }
CASES="pr_pkg_bare_root pr_pkg_bare_run pr_pkg_path_root"
bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" /tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx "$OUT" --jobs 1 --table "$D/print-pkg.tsv" $CASES
echo "== harness exit $?"
for c in $CASES; do echo "-- $c tool.out: $(head -c 300 "$OUT/$c/tool.out" 2>/dev/null | tr '\n' ' ')"; done
echo "== print pkg probe done $(date +%H:%M:%S)"
