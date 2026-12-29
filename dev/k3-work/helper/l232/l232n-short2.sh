#!/bin/sh
# l232n-short2.sh PREFIX probe|full (helper, 29 December 2026; opus, 09:13: the short-way tool does not find its own kernel beside it (exit 10, the first line of
# the C beside it). Its layout is made like opus's tool-gcc (generations/tool-gcc): the binary named lmx, and beside it lmx.c, lmx.build and lmx.lmx. The lmx.c is the
# quarantined source the binary was built from (its first two lines are those of generation 3, checked). probe: one case first (merge_model); full: the first forty
# (merge 25, instance 11, thread 4), then the rest, in the same place. A case that hits the memory limit by the guard pages alone is counted apart, not red.
# PREFIX is under /tmp/k3-coder- (the harness's rule).
set -u
R=/mnt/c/Nyasha_Planet/LMX
L=/tmp/k3-helper-l232n
GEN=/tmp/k3-coder-fast-jm232/generations/b/3
LISTS=$R/dev/k3-work/helper/jk232
TABLE=$R/dev/k3-work/opus/base232/acceptance_cases-232.tsv
PREFIX=${1:?usage: l232n-short2.sh PREFIX probe|full}
MODE=${2:?probe or full}
case "$PREFIX" in /tmp/k3-coder-*) ;; *) echo "PREFIX must be under /tmp/k3-coder-" >&2; exit 2;; esac
SUM=$L/summary.txt
C=$L/case-tree
S=$L/short-tool

[ -x "$L/q/run/tool" ] && [ -f "$L/q/lmx-qp3.c" ] || { echo "== short2: no quarantined tool or source" >> "$SUM"; exit 1; }
# the first two lines of the quarantined source must be those of generation 3
[ "$(head -n 2 "$L/q/lmx-qp3.c" | md5sum)" = "$(head -n 2 "$GEN/lmx.c" | md5sum)" ] || { echo "== short2: the first two lines differ from generation 3" >> "$SUM"; exit 1; }

rm -rf "$S"; mkdir -p "$S" || exit 2
cp "$L/q/run/tool" "$S/lmx" && cp "$L/q/lmx-qp3.c" "$S/lmx.c" && cp "$GEN/lmx.build" "$S/lmx.build" && cp "$GEN/lmx.lmx" "$S/lmx.lmx" || { echo "== short2: copies failed" >> "$SUM"; exit 1; }
echo "short2: layout as tool-gcc: lmx, lmx.c ($(wc -c < "$S/lmx.c") bytes, quarantined), lmx.build, lmx.lmx" >> "$SUM"

export LMX_CASE_WAY=short
export LMX_QUARANTINE=1
export LMX_LIBRARIES=$L/tree/third_party/lmx_c99_compact/vendor

if [ "$MODE" = probe ]; then
  bash "$C/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$C" "$S/lmx" "$PREFIX-probe" --jobs 1 --table "$TABLE" merge_model > "$L/short2-probe.log" 2>&1
  echo "== short2 probe merge_model: harness exit $? ; result $PREFIX-probe/results.tsv" >> "$SUM"
  cat "$PREFIX-probe/results.tsv" 2>/dev/null | cut -c1-200 >> "$SUM"
  exit 0
fi

first=$L/first40.txt
rest=$L/rest.txt
{ head -n 25 "$LISTS/cases-merge.txt"; cat "$LISTS/cases-instance.txt"; head -n 4 "$LISTS/cases-thread.txt"; } > "$first"
{ tail -n +26 "$LISTS/cases-merge.txt"; tail -n +5 "$LISTS/cases-thread.txt"; cat "$LISTS/cases-collect.txt" "$LISTS/cases-letter.txt"; } > "$rest"
# shellcheck disable=SC2046
bash "$C/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$C" "$S/lmx" "$PREFIX-first40" --jobs 1 --table "$TABLE" $(cat "$first") > "$L/short2-first40.log" 2>&1
echo "== short2 first40: harness exit $? ; results $PREFIX-first40/results.tsv" >> "$SUM"
# shellcheck disable=SC2046
bash "$C/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$C" "$S/lmx" "$PREFIX-rest" --jobs 1 --table "$TABLE" $(cat "$rest") > "$L/short2-rest.log" 2>&1
echo "== short2 rest: harness exit $? ; results $PREFIX-rest/results.tsv" >> "$SUM"
echo "== short2 batches done" >> "$SUM"
