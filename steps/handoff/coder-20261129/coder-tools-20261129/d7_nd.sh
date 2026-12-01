#!/bin/bash
# The native descriptor self-test of a set, function by function: a copy of dyn/native_descriptor_storage.lm2 beside a
# list whose rows name one function each (the answer is the function's own code, so a refusal says where it stopped).
# The list sits beside its fixture (the suite reads a row's source relative to its list).
#   bash d7_nd.sh STAGE TAG LABEL ACC_DIR        (set: TAG-tool01, TAG-feh01, TAG-rt02)
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
S=$1; TAG=$2; LABEL=$3; A=$4
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
RT=$S/$TAG-rt02
L=$A/lists; mkdir -p $L/dyn
while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done
echo "lock taken $(date '+%H:%M:%S')"
cd $S || exit 2
cp $R/selfbuild/tests/dyn/native_descriptor_storage.lm2 $L/dyn/nd_$LABEL.lm2
: > $L/nd.tsv
for f in nd_copy nd_weak_key nd_table_growth nd_failed_copy nd_selected_merge nd_qualified_preflight nd_qualified_alias nd_changed_leaf nd_storage_check; do
    printf 'machine\tdyn/nd_%s.lm2\t%s\t%s\t%s\n' "$LABEL" "0" "n" "$f" >> $L/nd.tsv
done
"$TOOL" 0 entry 0 -- suite $L/nd.tsv $R $S $B $FE $RT/driver.o $A/run $RT/driver-observe.o > $A/nd.log 2>&1
rmdir $T/machine.lock.d
echo "exit $? | $(grep -a -E '^SUITE' $A/nd.log | cut -c1-80)"
grep -a -E '^(PASS|FAIL) ' $A/nd.log | grep -v "\[exit\]" | sed "s/.*nd_${LABEL}.lm3*//" | cut -c1-140
