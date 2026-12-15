#!/bin/bash
# opus, 2026-11-29: the graph fixture set (665 rows, four parts) on an S1 candidate of the structural-call design, and
# the comparison with the verdicts of the accepted set (dev/acceptance/a4-wide/baseline-a2/graph-verdicts.tsv; A4
# 59867c678 published with all 665 equal to it). A copy of dev/acceptance/a4-wide/graph_set.sh with the tool given apart:
# the S1 candidates are built by the accepted S3 tool (dev/structural_call/opus/s1_build.sh). Under machine.lock.d; it
# refuses when the lock is held. Every changed row goes to the list with its reason (Fable, section 16): the script
# only lists them.
#   bash s1_graph_set.sh LABEL
set -u
LABEL=$1
R=C:/Nyasha_Planet/LMX
CF=$R/build2/codex_fix250generationchain01
TZ=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
LOCK=$TZ/machine.lock.d
W=$R/dev/acceptance/a4-wide
# The row lists with their full pins (expected_exit runs answer), rebuilt from coder's A2 records
# (dev/structural_call/opus/s1-set/make_lists.py) and published by Codex as the A4 inputs of W (7c177442c).
LISTS=$W
S=$R/build2/opus-s1/stage-$LABEL
TAG=opus-$LABEL
TOOL=$R/build2/opus-s3/stage-s3-01/opus-s301-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
RT=$S/$TAG-rt02
GRAPH=$S/$TAG-graph02/graph_trans-prod.exe
A=$R/build2/opus-s1/$LABEL/graph-set
BASE=$A/baseline-graph-rows
[ -x "$GRAPH" ] || { echo "SET-REFUSED: no graph tool $GRAPH"; exit 5; }
[ -e "$A" ] && { echo "SET-REFUSED: the receipts exist $A"; exit 5; }
mkdir -p "$A" "$BASE"
awk -F '\t' -v dir="$BASE" 'NR > 1 && NF >= 2 { print $2 > (dir "/" $1 ".verdict"); close(dir "/" $1 ".verdict") }' "$W/baseline-a2/graph-verdicts.tsv"
echo "base verdicts: $(ls "$BASE" | wc -l | tr -d ' ')"
if mkdir "$LOCK" 2>/dev/null; then echo "s1 graph set $LABEL $$, $(date '+%H:%M:%S')" > "$A.lock.txt"; else
  echo "SET-REFUSED: machine.lock.d exists"; exit 4
fi
finish() { rm -f "$A.lock.txt"; rmdir "$LOCK" 2>/dev/null; echo "lock released $(date '+%H:%M:%S')"; }
trap finish EXIT
echo "set: tool $(sha256sum $TOOL | cut -c1-8) frontend $(sha256sum $FE | cut -c1-8) runtime $(sha256sum $RT/driver.o | cut -c1-8) / $(sha256sum $RT/driver-observe.o | cut -c1-8) graph $(sha256sum $GRAPH | cut -c1-8)"
echo "graph set start $(date '+%H:%M:%S'), four parts, one after another"
FAILED=0
for p in 1 2 3 4; do
    python -I $W/rows_set.py $LISTS/graph-full-$p.tsv $A/graph-rows $S "$TOOL" "$FE" "$RT" "$GRAPH" $S/tests/graph > $A/graph-rows-part$p.out 2>&1
    RC=$?
    echo "part $p rc $RC | $(tail -n 1 $A/graph-rows-part$p.out | cut -c1-100)"
    [ $RC = 0 ] || FAILED=1
done
echo "graph set end $(date '+%H:%M:%S'): $(ls $A/graph-rows/*.verdict 2>/dev/null | wc -l) verdicts"
python -I $W/verdict_cmp.py $BASE $A/graph-rows $A/graph-compare.tsv > $A/verdict-cmp.out 2>&1
RC=$?
cut -c1-200 $A/verdict-cmp.out | head -n 80
echo "verdict_cmp rc $RC"
echo "done $(date '+%H:%M:%S')"
exit $FAILED
