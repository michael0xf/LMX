#!/bin/bash
# opus, 2026-11-29: one part of the graph fixture set on a candidate of s2_build.sh, into a new receipts directory, and
# its row-by-row comparison with the S1 run s1k04 (Codex, LMX-OPUS-S2K01-PART1-INVALID-20261129-01: part 1 of the
# s2k01 set ran while the machine was short of commit memory, and 166 of its rows failed to start the tool, exit
# 0xC0000142; that run stays as the witness of the failed start). Under machine.lock.d. Memory: the run refuses to
# start below FLOOR_MB of free commit memory, and after the run it counts the rows whose tool did not start
# (exit 3221225794): such a part is no result.
#   bash s2_graph_part.sh LABEL PART NAME
# LABEL is the candidate (build2/opus-s2/stage-LABEL), PART 1..4 (dev/acceptance/a4-wide/graph-full-PART.tsv), NAME the
# receipts directory under build2/opus-s2/LABEL/.
set -u
LABEL=$1; PART=$2; NAME=$3
FLOOR_MB=2500
R=C:/Nyasha_Planet/LMX
CF=$R/build2/codex_fix250generationchain01
TZ=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
LOCK=$TZ/machine.lock.d
W=$R/dev/acceptance/a4-wide
S=$R/build2/opus-s2/stage-$LABEL
TAG=opus-$LABEL
TOOL=$R/build2/opus-s3/stage-s3-01/opus-s301-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
RT=$S/$TAG-rt02
GRAPH=$S/$TAG-graph02/graph_trans-prod.exe
A=$R/build2/opus-s2/$LABEL/$NAME
S1ROWS=$R/build2/opus-s1/s1k04/graph-set/graph-rows
[ -x "$GRAPH" ] || { echo "PART-REFUSED: no graph tool $GRAPH"; exit 5; }
[ -e "$A" ] && { echo "PART-REFUSED: the receipts exist $A"; exit 5; }
free=$(powershell -NoProfile -Command "[math]::Round((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1024)" | tr -d '\r')
echo "free commit ${free} MB, floor ${FLOOR_MB} MB"
[ "${free:-0}" -ge $FLOOR_MB ] || { echo "PART-REFUSED: free commit memory below the floor"; exit 6; }
mkdir -p "$A"
if mkdir "$LOCK" 2>/dev/null; then echo "s2 graph part $LABEL $PART $$, $(date '+%H:%M:%S')" > "$A.lock.txt"; else
  echo "PART-REFUSED: machine.lock.d exists"; exit 4
fi
finish() { rm -f "$A.lock.txt"; rmdir "$LOCK" 2>/dev/null; echo "lock released $(date '+%H:%M:%S')"; }
trap finish EXIT
echo "set: tool $(sha256sum $TOOL | cut -c1-8) frontend $(sha256sum $FE | cut -c1-8) runtime $(sha256sum $RT/driver.o | cut -c1-8) / $(sha256sum $RT/driver-observe.o | cut -c1-8) graph $(sha256sum $GRAPH | cut -c1-8)"
echo "part $PART start $(date '+%H:%M:%S')"
python -I $W/rows_set.py $W/graph-full-$PART.tsv $A/graph-rows $S "$TOOL" "$FE" "$RT" "$GRAPH" $S/tests/graph > $A/graph-rows-part$PART.out 2>&1
RC=$?
echo "part $PART rc $RC | $(tail -n 1 $A/graph-rows-part$PART.out | cut -c1-100) | end $(date '+%H:%M:%S')"
nostart=$(grep -l '^exit 3221225794 ' $A/graph-rows/*.verdict 2>/dev/null | wc -l | tr -d ' ')
echo "rows whose tool did not start (exit 3221225794): $nostart"
# Row by row against s1k04: the verdict file of each row of this part, byte for byte.
same=0; diff_rows=""
for v in $A/graph-rows/*.verdict; do
    n=$(basename $v .verdict)
    if cmp -s "$v" "$S1ROWS/$n.verdict"; then same=$((same + 1)); else diff_rows="$diff_rows $n"; fi
done
echo "rows: $(ls $A/graph-rows/*.verdict | wc -l | tr -d ' '); equal to s1k04 byte for byte: $same"
for n in $diff_rows; do echo "DIFFERS $n"; echo "   s1k04: $(cut -c1-160 $S1ROWS/$n.verdict)"; echo "   $LABEL: $(cut -c1-160 $A/graph-rows/$n.verdict)"; done
[ "$nostart" = 0 ] || { echo "PART-INVALID: rows whose tool did not start"; exit 7; }
exit $RC
