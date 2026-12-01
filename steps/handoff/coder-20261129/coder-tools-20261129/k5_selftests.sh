#!/bin/bash
# The kernel self-tests (the dyn/graph_* rows of the repository's full-suite.tsv and the row of the K5a self-test) by
# `suite` on the candidate set of K5a, under the machine lock. The list is written into the stage for the run and
# removed.
#   bash k5_selftests.sh N        Output: <tmp>/k5-accept01/selftestsN and selftestsN.log
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
S=$CF/coder-k5-build-01
FE=$S/coder-k5-feh01/l2trans.exe
RT=$S/coder-k5-rt02
TOOL=$S/coder-k5-tool01/lmxtool-tool.exe
B=$CF/cold-candidate48/full48/g2/frontend
A=$TMP/k5-accept01/selftests$1
[ -e $A ] && { echo "selftests$1 exists"; exit 2; }
while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done
echo "selftests$1: lock taken at $(date '+%H:%M:%S')"
grep "dyn/graph_\|dyn/arena_hot_subsequence" C:/Nyasha_Planet/LMX/selfbuild/tests/full-suite.tsv > $S/tests/k5-selftests.tsv
echo "rows in the list: $(wc -l < $S/tests/k5-selftests.tsv)"
cd $S
"$TOOL" 0 entry 0 -- suite $S/tests/k5-selftests.tsv C:/Nyasha_Planet/LMX $S $B "$FE" $RT/driver.o $A $RT/driver-observe.o > $A.log 2>&1
RC=$?
rm -f $S/tests/k5-selftests.tsv
rmdir $T/machine.lock.d
echo "suite exit $RC at $(date '+%H:%M:%S')"
echo "PASS lines: $(grep -c '^PASS' $A.log)  FAIL lines: $(grep -c '^FAIL' $A.log)"
grep -E '^SUITE ' $A.log | cut -c1-200
cut -f1,2 $A/failures.tsv 2>/dev/null | cut -c1-160
