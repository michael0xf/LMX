#!/bin/bash
# opus, 2026-11-29 (LMX-A4-WIDE-RECOVERY-20261129-02, LMX-A4-WIDE-SOURCES-IN-DEV-20261129-04): a copy of coder's script
# from steps/handoff/coder-20261129/coder-tools-20261129/, changed only in the paths of the removed infrastructure.
# coder: only the graph fixture set of a chain (the tail of d5_wide.sh): under the machine lock, nothing beside it,
# the 665 rows in four parallel parts, then the comparison with a base run of verdicts.
#   bash graph_set.sh STAGE TAG ACC_DIR BASE_GRAPH_DIR
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
TMP=C:/Nyasha_Planet/LMX/dev/acceptance/a4-wide
REC=C:/Nyasha_Planet/LMX/dev/acceptance/a4-wide
S=$1; TAG=$2; A=$3; BASE=$4
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
RT=$S/$TAG-rt02
GRAPH=$S/$TAG-graph02/graph_trans-prod.exe
mkdir -p $A
lock() { while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done; echo "lock taken $(date '+%H:%M:%S')"; }
unlock() { rmdir $T/machine.lock.d; }
lock
echo "set: tool $(sha256sum $TOOL | cut -c1-8) frontend $(sha256sum $FE | cut -c1-8) runtime $(sha256sum $RT/driver.o | cut -c1-8) / $(sha256sum $RT/driver-observe.o | cut -c1-8) graph $(sha256sum $GRAPH | cut -c1-8)"
echo "graph set start $(date '+%H:%M:%S'), four parts, one after another"
FAILED=0
for p in 1 2 3 4; do
    python -I $TMP/rows_set.py $REC/graph-full-$p.tsv $A/graph-rows $S "$TOOL" "$FE" "$RT" "$GRAPH" $S/tests/graph > $A/graph-rows-part$p.out 2>&1
    RC=$?
    echo "part $p rc $RC"
    [ $RC = 0 ] || FAILED=1
done
for p in 1 2 3 4; do echo "part $p: $(tail -n 1 $A/graph-rows-part$p.out | cut -c1-100)"; done
unlock
echo "graph set end $(date '+%H:%M:%S'): $(ls $A/graph-rows/*.verdict 2>/dev/null | wc -l) verdicts"
python -I $TMP/verdict_cmp.py $BASE $A/graph-rows $A/graph-compare.tsv > $A/verdict-cmp.out 2>&1
RC=$?
cut -c1-200 $A/verdict-cmp.out | head -n 60
echo "verdict_cmp rc $RC"
[ $RC = 0 ] || FAILED=1
echo "done $(date '+%H:%M:%S')"
# opus: any part that did not end with 0, or a comparison that did not, is the answer of this script.
exit $FAILED
