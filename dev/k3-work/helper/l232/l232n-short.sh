#!/bin/sh
# l232n-short.sh PREFIX (helper, 29 December 2026; opus, 09:10: the batches of 232N run the SHORT way, LMX_CASE_WAY=short. The program then takes the kernel's C
# from beside the tool, so the quarantined lmx.c goes beside the tool (with lmx.build and lmx.lmx), and the cases run on the guarded memory). One place now:
# the first forty (merge 25, instance 11, thread 4) first, then the rest in the same place. Uses the tree and the quarantined tool that l232n-run.sh made
# (/tmp/k3-helper-l232n); builds nothing. A case that hits the memory limit (ulimit 1212 MiB) by the guard pages alone is counted apart, not red.
# PREFIX is under /tmp/k3-coder- (the harness's rule): the outputs are PREFIX-first40 and PREFIX-rest.
set -u
R=/mnt/c/Nyasha_Planet/LMX
L=/tmp/k3-helper-l232n
Q=$L/q/run
GEN=/tmp/k3-coder-fast-jm232/generations/b/3
LISTS=$R/dev/k3-work/helper/jk232
TABLE=$R/dev/k3-work/opus/base232/acceptance_cases-232.tsv
PREFIX=${1:?usage: l232n-short.sh PREFIX (under /tmp/k3-coder-)}
case "$PREFIX" in /tmp/k3-coder-*) ;; *) echo "PREFIX must be under /tmp/k3-coder-" >&2; exit 2;; esac
SUM=$L/summary.txt
C=$L/case-tree

[ -x "$Q/tool" ] && [ -f "$Q/tool.lmx" ] || { echo "== short: no quarantined tool in $Q" >> "$SUM"; exit 1; }
[ -f "$L/q/lmx-qp.c" ] && grep -q 'quarantine_poison_(bytes, capacity);' "$L/q/lmx-qp.c" || { echo "== short: the quarantined C does not hold the guard" >> "$SUM"; exit 1; }
[ -d "$C/tools/lmx_dev" ] && [ -f "$TABLE" ] || { echo "== short: no case tree or table" >> "$SUM"; exit 1; }

# the quarantined C beside the tool, with the build row and the text of generation 3 (the short way takes the kernel's C from there)
cp "$L/q/lmx-qp.c" "$Q/lmx.c" && cp "$GEN/lmx.build" "$Q/lmx.build" && cp "$GEN/lmx.lmx" "$Q/lmx.lmx" || { echo "== short: copies beside the tool failed" >> "$SUM"; exit 1; }
echo "short: quarantined C beside the tool: $(wc -c < "$Q/lmx.c") bytes; the guard call at line $(grep -n 'quarantine_poison_(bytes, capacity);' "$Q/lmx.c" | head -n 1 | cut -d: -f1)" >> "$SUM"

export LMX_CASE_WAY=short
export LMX_QUARANTINE=1
export LMX_LIBRARIES=$L/tree/third_party/lmx_c99_compact/vendor

first=$L/first40.txt
rest=$L/rest.txt
{ head -n 25 "$LISTS/cases-merge.txt"; cat "$LISTS/cases-instance.txt"; head -n 4 "$LISTS/cases-thread.txt"; } > "$first"
{ tail -n +26 "$LISTS/cases-merge.txt"; tail -n +5 "$LISTS/cases-thread.txt"; cat "$LISTS/cases-collect.txt" "$LISTS/cases-letter.txt"; } > "$rest"
echo "short: first forty $(grep -c . "$first") cases, rest $(grep -c . "$rest") cases; way $LMX_CASE_WAY" >> "$SUM"

# shellcheck disable=SC2046
bash "$C/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$C" "$Q/tool" "$PREFIX-first40" --jobs 1 --table "$TABLE" $(cat "$first") > "$L/short-first40.log" 2>&1
echo "== short first40: harness exit $? ; results $PREFIX-first40/results.tsv" >> "$SUM"
# shellcheck disable=SC2046
bash "$C/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$C" "$Q/tool" "$PREFIX-rest" --jobs 1 --table "$TABLE" $(cat "$rest") > "$L/short-rest.log" 2>&1
echo "== short rest: harness exit $? ; results $PREFIX-rest/results.tsv" >> "$SUM"
echo "== short batches done" >> "$SUM"
cat "$SUM"
