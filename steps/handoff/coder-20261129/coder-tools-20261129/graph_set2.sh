#!/bin/bash
# coder: the graph fixture set of a built set from a list of four parts at an explicit place (graph_set.sh reads the
# baseline lists of the pipeline directory; this one takes the list directory and the prefix): under the machine lock,
# the rows in four parallel parts, then the comparison with a base run of verdicts.
#   bash graph_set2.sh STAGE TAG ACC_DIR BASE_GRAPH_DIR LIST_DIR PREFIX
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
S=$1; TAG=$2; A=$3; BASE=$4; L=$5; P=$6
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
RT=$S/$TAG-rt02
GRAPH=$S/$TAG-graph02/graph_trans-prod.exe
mkdir -p $A
lock() { while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done; echo "lock taken $(date '+%H:%M:%S')"; }
unlock() { rmdir $T/machine.lock.d; }
lock
echo "set: tool $(sha256sum $TOOL | cut -c1-8) frontend $(sha256sum $FE | cut -c1-8) runtime $(sha256sum $RT/driver.o | cut -c1-8) / $(sha256sum $RT/driver-observe.o | cut -c1-8) graph $(sha256sum $GRAPH | cut -c1-8)"
echo "graph set start $(date '+%H:%M:%S'), four parts, lists $L/$P"
for p in 1 2 3 4; do
    python -I $TMP/rows_set.py $L/$P-$p.tsv $A/graph-rows $S "$TOOL" "$FE" "$RT" "$GRAPH" $S/tests/graph > $A/graph-rows-part$p.out 2>&1 &
done
wait
for p in 1 2 3 4; do echo "part $p: $(tail -n 1 $A/graph-rows-part$p.out | cut -c1-100)"; done
unlock
echo "graph set end $(date '+%H:%M:%S'): $(ls $A/graph-rows/*.verdict | wc -l) verdicts"
python -I $TMP/verdict_cmp.py $BASE $A/graph-rows $A/graph-compare.tsv 2>&1 | cut -c1-200 | head -n 8
echo "done $(date '+%H:%M:%S')"
