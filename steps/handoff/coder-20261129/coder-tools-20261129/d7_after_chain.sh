#!/bin/bash
# The small checks of a finished d7 chain, one after another (each under the machine lock):
#   1. the test file and the manifest of the repository tree put into the stage; manifest, verify repo, verify stage
#      with the chain's tool; the hashes of the chain's products noted again (they are not rebuilt);
#   2. the two rows of the defect and the other full-list rows naming immutable (list beside its fixtures);
#   3. the native descriptor self-test function by function.
#   bash d7_after_chain.sh STAGE TAG ACC_DIR
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
S=$1; TAG=$2; A=$3
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
RT=$S/$TAG-rt02
mkdir -p $A
lock() { while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done; echo "lock taken $(date '+%H:%M:%S')"; }
unlock() { rmdir $T/machine.lock.d; }
lock
cd $S || exit 2
# 1. the final tree in the stage
"$TOOL" 0 entry 0 -- manifest $R/selfbuild/inputs.list $R/selfbuild $A/manifest-final.sha256 > $A/manifest-final.log 2>&1
echo "manifest exit $? | $(wc -l < $A/manifest-final.sha256) files, sha $(sha256sum $A/manifest-final.sha256 | cut -c1-8); tree inputs.sha256 before $(sha256sum $R/selfbuild/inputs.sha256 | cut -c1-8)"
cp $A/manifest-final.sha256 $R/selfbuild/inputs.sha256
"$TOOL" 0 entry 0 -- verify $A/manifest-final.sha256 $R/selfbuild > $A/verify-repo-final.log 2>&1
echo "verify repo exit $?"
cp $A/manifest-final.sha256 $S/inputs.sha256
cp $R/selfbuild/tests/dyn/native_descriptor_storage.lm2 $S/tests/dyn/native_descriptor_storage.lm2
"$TOOL" 0 entry 0 -- verify $A/manifest-final.sha256 $S > $A/verify-stage-final.log 2>&1
echo "verify stage exit $?"
echo "products: tool $(sha256sum $TOOL | cut -c1-8) frontend $(sha256sum $FE | cut -c1-8) runtime $(sha256sum $RT/driver.o | cut -c1-8) / $(sha256sum $RT/driver-observe.o | cut -c1-8) graph $(sha256sum $S/$TAG-graph02/graph_trans-prod.exe | cut -c1-8)"
# 2. the rows naming immutable
L=$A/lists; mkdir -p $L/dyn
cp $R/selfbuild/tests/dyn/immutable_*.lm2 $L/dyn/
grep -E "immutable" $R/selfbuild/tests/full-suite.tsv | grep -v "^#" > $L/immutable.tsv
printf 'runs\timmutable_formal.lm2\t7\tnf\nruns\timmutable_formal_cell.lm2\t7\tn\n' > $L/two.tsv
"$TOOL" 0 entry 0 -- suite $L/two.tsv $R $S $B $FE $RT/driver.o $A/two $RT/driver-observe.o > $A/two.log 2>&1
echo "two rows: $(grep -a -E '^SUITE' $A/two.log | cut -c1-80)"
grep -a -E '^(PASS|FAIL) ' $A/two.log | grep -v "\[exit\]" | cut -c1-150
"$TOOL" 0 entry 0 -- suite $L/immutable.tsv $R $S $B $FE $RT/driver.o $A/immutable $RT/driver-observe.o > $A/immutable.log 2>&1
echo "rows naming immutable: $(grep -a -E '^SUITE' $A/immutable.log | cut -c1-80)"
grep -a -E '^FAIL ' $A/immutable.log | grep -v "\[exit\]" | cut -c1-150
unlock
# 3. the native descriptor self-test, function by function
bash $TMP/d7_nd.sh $S $TAG after $A/nd-after 2>&1 | cut -c1-150
echo "done $(date '+%H:%M:%S')"
