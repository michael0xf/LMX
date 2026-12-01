#!/bin/bash
# The wider checks of a chain built by k3n_chain.sh: STAGE holds TAG-tool01, TAG-feh01, TAG-rt02, TAG-graph02.
# Under the machine lock, one after another: the kernel self-tests (15 rows), the full list (234 rows); then, with
# the lock free and nothing beside it, the regression list of the small fixes (272 rows). Nothing runs beside a
# suite: a tool process started beside the suite's frontend builds dies at start (0xC0000142, free commit ~3.3 GB).
#   bash d7_wide.sh STAGE TAG ACC_DIR
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
S=$1; TAG=$2; A=$3
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
RT=$S/$TAG-rt02
GRAPH=$S/$TAG-graph02/graph_trans-prod.exe
mkdir -p $A
lock() { while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done; echo "lock taken $(date '+%H:%M:%S')"; }
unlock() { rmdir $T/machine.lock.d; }
lock
cd $S || exit 2
echo "set: tool $(sha256sum $TOOL | cut -c1-8) frontend $(sha256sum $FE | cut -c1-8) runtime $(sha256sum $RT/driver.o | cut -c1-8) / $(sha256sum $RT/driver-observe.o | cut -c1-8) graph $(sha256sum $GRAPH | cut -c1-8)"
grep "dyn/graph_\|dyn/arena_hot_subsequence" $R/selfbuild/tests/full-suite.tsv > $S/tests/d7-selftests.tsv
"$TOOL" 0 entry 0 -- suite $S/tests/d7-selftests.tsv $R $S $B $FE $RT/driver.o $A/selftests $RT/driver-observe.o > $A/selftests.log 2>&1
echo "selftests exit $? | $(grep -a -E '^SUITE' $A/selftests.log | cut -c1-80)"
grep -a -E '^FAIL ' $A/selftests.log | grep -v "\[exit\]" | awk '{print $2, $3, $4}' | sort | uniq -c | cut -c1-120
rm -f $S/tests/d7-selftests.tsv
echo "full list start $(date '+%H:%M:%S')"
"$TOOL" 0 entry 0 -- suite $R/selfbuild/tests/full-suite.tsv $R $S $B $FE $RT/driver.o $A/full $RT/driver-observe.o > $A/full-suite.log 2>&1
RC=$?
unlock
echo "full list exit $RC end $(date '+%H:%M:%S') | $(grep -a -E '^SUITE' $A/full-suite.log | cut -c1-80)"
echo "PASS lines $(grep -a -c -E '^PASS ' $A/full-suite.log) FAIL lines $(grep -a -c -E '^FAIL ' $A/full-suite.log)"
grep -a -E '^FAIL ' $A/full-suite.log | grep -v "\[exit\]" | awk '{print $2}' | sort -u > $A/full-red-names.txt
echo "red names: $(wc -l < $A/full-red-names.txt)"
grep -a -E '^(PASS|FAIL) ' $A/full-suite.log | grep -E "immutable_formal|native_descriptor_storage" | cut -c1-140
python $TMP/rows_set.py "$T/w21-7-smallfix-12-coder/regression.tsv" $A/graph-rows $S "$TOOL" "$FE" "$RT" "$GRAPH" "$S/tests/graph" > $A/graph-rows.out 2>&1
echo "graph rows exit $? end $(date '+%H:%M:%S'): $(tail -n 2 $A/graph-rows.out | tr '\n' ' ' | cut -c1-200)"
echo "done $(date '+%H:%M:%S')"
