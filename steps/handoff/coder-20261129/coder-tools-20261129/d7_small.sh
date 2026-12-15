#!/bin/bash
# The small checks of the d7 slice on the candidate chain and on the accepted one, under one machine lock:
#   the two rows of the defect and the other full-list rows naming immutable (both sets); the three RR2 qualifier rows
#   of the kernel smoke list (both sets); the native descriptor self-test function by function (both sets).
#   bash d7_small.sh ACC_DIR
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
A=$1
mkdir -p $A
L=$A/lists; mkdir -p $L/dyn $L/rr2
cp $R/selfbuild/tests/dyn/immutable_*.lm2 $L/dyn/
cp $R/selfbuild/tests/rr2/*.lm2 $L/rr2/
grep -E "immutable" $R/selfbuild/tests/full-suite.tsv | grep -v "^#" > $L/immutable.tsv
printf 'runs\tdyn/immutable_formal.lm2\t7\tnf\nruns\tdyn/immutable_formal_cell.lm2\t7\tn\n' > $L/two.tsv
grep "rr2/" $R/selfbuild/tests/smoke-kernel225.tsv > $L/rr2.tsv
while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done
echo "lock taken $(date '+%H:%M:%S')"
run() { # run SET-STAGE TAG LIST OUT
    local S=$1 TAG=$2 LIST=$3 OUT=$4
    (cd $S && "$S/$TAG-tool01/lmxtool-tool.exe" 0 entry 0 -- suite $LIST $R $S $B $S/$TAG-feh01/l2trans.exe $S/$TAG-rt02/driver.o $OUT $S/$TAG-rt02/driver-observe.o > $OUT.log 2>&1)
    echo "[$TAG] $(basename $LIST): exit $? | $(grep -a -E '^SUITE' $OUT.log | cut -c1-70)"
    grep -a -E '^(PASS|FAIL) ' $OUT.log | grep -v "\[exit\]" | awk '{print "   " $1, $2, $3, $4, $5, $6}' | sort | uniq -c | awk '{ $1=""; print "  " $0 }' | cut -c1-150
}
N=$CF/coder-d7-build-02; G=$CF/coder-gate-build-01
run $N coder-d7 $L/two.tsv $A/cand-two
run $N coder-d7 $L/immutable.tsv $A/cand-immutable
run $G coder-gate $L/immutable.tsv $A/head-immutable
run $N coder-d7 $L/rr2.tsv $A/cand-rr2
run $G coder-gate $L/rr2.tsv $A/head-rr2
rmdir $T/machine.lock.d
echo "lock released $(date '+%H:%M:%S')"
bash $TMP/d7_nd.sh $N coder-d7 after $A/nd-after 2>&1 | cut -c1-150
bash $TMP/d7_nd.sh $G coder-gate head $A/nd-head 2>&1 | cut -c1-150
echo "done $(date '+%H:%M:%S')"
