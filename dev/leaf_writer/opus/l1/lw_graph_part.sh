#!/bin/bash
# opus, 2026-11-30: one part of the graph fixture set on a leaf-writer candidate of lw_build.sh (copied from pw2_graph_part.sh; base pwc02), into a new receipts
# directory, and its row-by-row comparison with the published S2 fix (s2k04): the verdict file of each row, byte for
# byte. The rows that differ are judged against the lists of the counters pwn01 and pwn02 and their outcomes by the rule
# (dev/physical_write/opus/counter*/lists); a row that differs and stands in no list is a failure of the prediction.
# The set lists are the candidate's copies (lists/graph-full-PART.tsv): the pins of rows a and b are those of the new
# expectations (Fable 9.7). The candidate's own tool runs the rows (it was built by build-self from the candidate's
# stage). Under machine.lock.d; the run refuses to start below FLOOR_MB of free commit memory, and a part with rows
# whose tool did not start (exit 3221225794) is no result.
#   bash pw_graph_part.sh LABEL PART NAME [REPO]
# REPO (helper, 4 Dec 2026): the checkout root; the default keeps the old direct call on Windows.
# run_lw_parts.sh passes its own R, because this script is copied into the receipts and runs from there.
set -u
LABEL=$1; PART=$2; NAME=$3
# Windows/Linux default 2500 MB of free commit; Darwin MemAvailable-equivalent is tighter on an 8 GB host —
# PART_FLOOR_MB overrides. (Mac self-build, 5 Dec 2026.)
FLOOR_MB=${PART_FLOOR_MB:-2500}
case "$(uname -s 2>/dev/null)" in Darwin) FLOOR_MB=${PART_FLOOR_MB:-900} ;; esac
R=${4:-}
if [ -z "$R" ]; then
  R=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && { pwd -W 2>/dev/null || pwd; })
fi
PY=
for _c in python3 python; do
  if command -v "$_c" >/dev/null 2>&1 && "$_c" -I -B -c pass >/dev/null 2>&1; then PY=$(command -v "$_c"); break; fi
done
[ -n "$PY" ] || { echo "PART-REFUSED: no python"; exit 5; }
free_mem() {
  if [ -r /proc/meminfo ]; then
    awk '/MemAvailable:/ {printf "%d", $2/1024}' /proc/meminfo
  elif command -v powershell >/dev/null 2>&1; then
    powershell -NoProfile -Command "[math]::Round((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1024)" | tr -d '\r'
  else
    /usr/bin/vm_stat 2>/dev/null | awk '
      /page size of/ { ps = $8 }
      /^Pages free:/ { gsub(/\./, "", $3); f = $3 }
      /^Pages speculative:/ { gsub(/\./, "", $3); s = $3 }
      /^Pages inactive:/ { gsub(/\./, "", $3); i = $3 }
      /^Pages purgeable:/ { gsub(/\./, "", $3); p = $3 }
      END { if (ps + 0 == 0) ps = 4096; printf "%d", int((f + s + i + p) * ps / 1024 / 1024) }
    '
  fi
}
CF=$R/build2/codex_fix250generationchain01
TZ=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
LOCK=$TZ/machine.lock.d
ROWS=$R/steps/handoff/coder-20261129/coder-tools-20261129/rows_set.py
L=$R/dev/acceptance/a4-wide   # the published lists: rows a, b and c keep their pins (second design)
S=$R/build2/opus-lw/stage-$LABEL
# The fixtures are the stage's own tests: the texts the stage was built with. A stage built from the seed holds
# only the old tests; that caller exports FIXTURES=$R/selfbuild/tests/graph. The checkout's set is not the default
# of an s5 stage: it lags behind the line (coder, 4 Dec 2026, see run_lw_parts.sh).
FIXTURES=${FIXTURES:-$S/tests/graph}
TAG=opus-$LABEL
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
RT=$S/$TAG-rt02
GRAPH=$S/$TAG-graph02/graph_trans-prod.exe
A=$R/build2/opus-lw/$LABEL/$NAME
BASE_ROWS=$R/build2/opus-pw/pwc02
[ -x "$GRAPH" ] || { echo "PART-REFUSED: no graph tool $GRAPH"; exit 5; }
[ -x "$TOOL" ] || { echo "PART-REFUSED: no candidate tool $TOOL"; exit 5; }
[ -e "$A" ] && { echo "PART-REFUSED: the receipts exist $A"; exit 5; }
free=$(free_mem)
echo "free commit ${free} MB, floor ${FLOOR_MB} MB"
[ "${free:-0}" -ge $FLOOR_MB ] || { echo "PART-REFUSED: free commit memory below the floor"; exit 6; }
mkdir -p "$A"
if mkdir "$LOCK" 2>/dev/null; then echo "pw graph part $LABEL $PART $$, $(date '+%H:%M:%S')" > "$A.lock.txt"; else
  echo "PART-REFUSED: machine.lock.d exists"; exit 4
fi
finish() { rm -f "$A.lock.txt"; rmdir "$LOCK" 2>/dev/null; echo "lock released $(date '+%H:%M:%S')"; }
trap finish EXIT
echo "set: tool $(sha256sum $TOOL | cut -c1-8) frontend $(sha256sum $FE | cut -c1-8) runtime $(sha256sum $RT/driver.o | cut -c1-8) / $(sha256sum $RT/driver-observe.o | cut -c1-8) graph $(sha256sum $GRAPH | cut -c1-8)"
echo "part $PART start $(date '+%H:%M:%S')"
"$PY" -I "$ROWS" "$L/graph-full-$PART.tsv" $A/graph-rows $S "$TOOL" "$FE" "$RT" "$GRAPH" "$FIXTURES" > $A/graph-rows-part$PART.out 2>&1
RC=$?
echo "part $PART rc $RC | $(tail -n 1 $A/graph-rows-part$PART.out | cut -c1-100) | end $(date '+%H:%M:%S')"
nostart=$(grep -l '^exit 3221225794 ' $A/graph-rows/*.verdict 2>/dev/null | wc -l | tr -d ' ')
echo "rows whose tool did not start (exit 3221225794): $nostart"
same=0; diff_rows=""
for v in $A/graph-rows/*.verdict; do
    n=$(basename $v .verdict)
    b=$(ls $BASE_ROWS/graph-part*/graph-rows/$n.verdict 2>/dev/null | head -n 1)
    if [ -n "$b" ] && cmp -s "$v" "$b"; then same=$((same + 1)); else diff_rows="$diff_rows $n"; fi
done
echo "rows: $(ls $A/graph-rows/*.verdict | wc -l | tr -d ' '); equal to pwc02 byte for byte: $same"
for n in $diff_rows; do
    b=$(ls $BASE_ROWS/graph-part*/graph-rows/$n.verdict 2>/dev/null | head -n 1)
    echo "DIFFERS $n"; echo "   pwc02: $(cut -c1-160 $b 2>/dev/null)"; echo "   $LABEL: $(cut -c1-160 $A/graph-rows/$n.verdict)"
done
[ "$nostart" = 0 ] || { echo "PART-INVALID: rows whose tool did not start"; exit 7; }
exit $RC
