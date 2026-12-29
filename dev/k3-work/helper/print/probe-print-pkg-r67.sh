#!/bin/sh
# probe-print-pkg-r67.sh (helper, 29 December 2026; one room job, the cases in order, so that the package in the probe tree is never replaced under a running case):
# r6 = the package with include <stddef.h> first and import: @layout under its body group (pkg-variant/helperprint.lm2), the program unchanged;
# r7a = the repo's package, the program with the call through a local v (pr_pkg_run_v); r7b = the package with show (pkg-show/helperprint.lm2), the program with show.
# Each case is one harness run on tool 232 (tool-gcc, short way); its package and its program are put into the probe tree first. The words of a refusal are printed here.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/print
REPO=/mnt/c/Nyasha_Planet/LMX
T=/tmp/k3-helper-bracket-tree
TOOL=/tmp/k3-coder-fast-jm232/generations/tool-gcc/lmx
export LMX_CASE_WAY=short
mkdir -p "$T/lmx-dev/libraries/helperprint" || exit 2

run_case() {
  tag=$1; pkg=$2; prog=$3; table=$4; case_name=$5
  cp "$pkg" "$T/lmx-dev/libraries/helperprint/helperprint.lm2" || return 2
  cp "$D/programs/$prog.lm2" "$D/programs/$prog.out" "$T/lmx-dev/kernel-3/programs/" || return 2
  OUT=/tmp/k3-coder-helper-print-pkg-$tag
  [ -e "$OUT" ] && { echo "out exists: $OUT"; return 2; }
  bash "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$TOOL" "$OUT" --jobs 1 --table "$table" "$case_name"
  echo "== $tag harness exit $?"
  echo "-- $tag tool.out: $(head -c 300 "$OUT/$case_name/tool.out" 2>/dev/null | tr '\n' ' ')"
  echo "-- $tag run.out bytes: $(wc -c < "$OUT/$case_name/run.out" 2>/dev/null)"
}

run_case r6 "$D/pkg-variant/helperprint.lm2" pr_pkg_path_run "$D/print-pkg-r2.tsv" pr_pkg_path_run
run_case r7a "$REPO/lmx-dev/libraries/helperprint/helperprint.lm2" pr_pkg_run_v "$D/print-pkg-r7.tsv" pr_pkg_run_v
run_case r7b "$D/pkg-show/helperprint.lm2" pr_pkg_show "$D/print-pkg-r7.tsv" pr_pkg_show
echo "== print pkg r6 r7 done $(date +%H:%M:%S)"
