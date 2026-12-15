#!/bin/bash
# coder: the second run of the rows of the graph fixture set that have no verdict after the first run (the 123 rows
# whose tool did not initialize, and control_flow): the candidate on the rows that are not done, compared with the
# verdicts of the base; and in the same window, under the same lock, the one row that meets the bound run on the BASE
# set by the same repaired runner, so that the outcome of that row is measured on both sets by one runner
# (Sol, SOL-CODER-P1-GRAPH-RECOVERY-WINDOW-20261128). The stop of a row is rows_set.py's (TerminateProcess, checked).
#   bash graph_second.sh STAGE TAG ACC_DIR BASE_GRAPH_DIR BASE_STAGE BASE_TAG OUT_DIR
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
LISTS=$T/w21-7-g1g2-20261125
S=$1; TAG=$2; A=$3; BASE=$4; BS=$5; BT=$6; OUT=$7
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
RT=$S/$TAG-rt02
GRAPH=$S/$TAG-graph02/graph_trans-prod.exe
BTOOL=$BS/$BT-tool01/lmxtool-tool.exe
BFE=$BS/$BT-feh01/l2trans.exe
BRT=$BS/$BT-rt02
BGRAPH=$BS/$BT-graph02/graph_trans-prod.exe
mkdir -p $OUT/base/graph-rows
head -n 1 $LISTS/graph-full-1.tsv > $OUT/control_flow.tsv
grep -a "^control_flow" $LISTS/graph-full-1.tsv >> $OUT/control_flow.tsv
lock() { while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done; echo "lock taken $(date '+%H:%M:%S')"; }
unlock() { rmdir $T/machine.lock.d; }
echo "verdicts before: $(ls $A/graph-rows/*.verdict | wc -l)"
lock
echo "second run start $(date '+%H:%M:%S')"
python -I $TMP/rows_set.py $LISTS/graph-full-1.tsv $A/graph-rows $S "$TOOL" "$FE" "$RT" "$GRAPH" $S/tests/graph > $OUT/part1.out 2>&1 &
P1=$!
python -I $TMP/rows_set.py $OUT/control_flow.tsv $OUT/base/graph-rows $BS "$BTOOL" "$BFE" "$BRT" "$BGRAPH" $BS/tests/graph > $OUT/base-part.out 2>&1 &
P2=$!
wait $P1 $P2
unlock
echo "part 1 of the second run: $(tail -n 1 $OUT/part1.out | cut -c1-120)"
echo "the base row under the repaired runner: $(tail -n 1 $OUT/base-part.out | cut -c1-120)"
echo "control_flow, candidate (second run): $(cat $A/graph-rows/control_flow.verdict 2>/dev/null)"
echo "control_flow, base, accepted set:     $(cat $BASE/control_flow.verdict 2>/dev/null)"
echo "control_flow, base, repaired runner:  $(cat $OUT/base/graph-rows/control_flow.verdict 2>/dev/null)"
echo "second run end $(date '+%H:%M:%S'): $(ls $A/graph-rows/*.verdict | wc -l) verdicts"
python -I $TMP/verdict_cmp.py $BASE $A/graph-rows $A/graph-compare.tsv 2>&1 | cut -c1-200 | head -n 20
echo "SECOND-DONE $(date '+%H:%M:%S')"
