#!/bin/bash
# A candidate runtime of the d7 slice from the working tree, in its own stage (a copy of the gate stage without its
# products, with the changed sources of the tree put in place), then suite lists on it: the two rows of the defect,
# the other rows of the full list that name immutable, and the kernel self-tests. The machine lock is held for the
# build only. The repository's working tree is not written.
#   bash d7_probe.sh STAGE LABEL ACC_DIR
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
FROM=$CF/coder-gate-build-01
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
S=$1; LABEL=$2; A=$3
TOOL=$FROM/coder-gate-tool01/lmxtool-tool.exe
FE=$FROM/coder-gate-feh01/l2trans.exe
RT=$S/$LABEL
PS="powershell -NoProfile -ExecutionPolicy Bypass -File $T/accept-tools/guarded_build.ps1"
mkdir -p $A
while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done
echo "lock taken $(date '+%H:%M:%S')"
cd $S || exit 2
$PS -Tool $TOOL -Dir $S -Log $A/build-rt.log -Out $A/build-rt.guard -FloorMB 600 -ToolArgs "0 entry 0 -- build-runtime $R $S $B $FE $LABEL"
RC=$?
rmdir $T/machine.lock.d
echo "build-runtime exit $RC | $(tail -n 1 $A/build-rt.guard)"
[ $RC = 0 ] || exit 1
echo "runtime: driver.o $(sha256sum $RT/driver.o | cut -c1-16) observe $(sha256sum $RT/driver-observe.o | cut -c1-16) (gate set fe093e74 / f7eb3de9)"
# the lists live beside copies of their fixtures (the suite reads a row's source relative to its list)
L=$A/lists; mkdir -p $L
cp $R/selfbuild/tests/dyn/immutable_formal.lm2 $R/selfbuild/tests/dyn/immutable_formal_cell.lm2 $L/
grep -E "immutable" $R/selfbuild/tests/full-suite.tsv | grep -v "^#" > $L/immutable.tsv
printf 'runs\timmutable_formal.lm2\t7\tnf\nruns\timmutable_formal_cell.lm2\t7\tn\n' > $L/two.tsv
"$TOOL" 0 entry 0 -- suite $L/two.tsv $R $S $B $FE $RT/driver.o $A/two $RT/driver-observe.o > $A/two.log 2>&1
echo "two rows: $(grep -a -E '^SUITE' $A/two.log | cut -c1-80)"
grep -a -E '^(PASS|FAIL) ' $A/two.log | grep -v "\[exit\]" | cut -c1-150
mkdir -p $L/dyn && cp $R/selfbuild/tests/dyn/immutable_*.lm2 $L/dyn/ && "$TOOL" 0 entry 0 -- suite $L/immutable.tsv $R $S $B $FE $RT/driver.o $A/immutable $RT/driver-observe.o > $A/immutable.log 2>&1
echo "rows naming immutable: $(grep -a -E '^SUITE' $A/immutable.log | cut -c1-80)"
grep -a -E '^FAIL ' $A/immutable.log | grep -v "\[exit\]" | cut -c1-150
echo "done $(date '+%H:%M:%S')"
