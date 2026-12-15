#!/bin/bash
# Run ONE machine row (a kernel self-test) by `suite` on the candidate set, under the machine lock.
#   bash k3n_one_test.sh TEST_PATH FN TAG
# Prints the verdict lines and the logs of the test's directory. Output: k3n-accept01/one-TAG
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
S=$CF/coder-k3n-build-01
A=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/k3n-accept01
TEST=$1; FN=$2; TAG=$3
OUT=$A/one-$TAG
if ! mkdir $T/machine.lock.d 2>/dev/null; then echo "LOCKED: another producer holds the machine"; exit 4; fi
printf 'machine\t%s\t7\tnf\t%s\n' "$TEST" "$FN" > $S/tests/k3n-one.tsv
cp $S/tests/k3n-one.tsv $A/one-$TAG.tsv
rm -rf $OUT
cd $S
$S/coder-k3n-tool01/lmxtool-tool.exe 0 entry 0 -- suite $S/tests/k3n-one.tsv C:/Nyasha_Planet/LMX $S $CF/cold-candidate48/full48/g2/frontend $S/coder-k3n-feh01/l2trans.exe $S/coder-k3n-rt02/driver.o $OUT $S/coder-k3n-rt02/driver-observe.o > $A/one-$TAG.log 2>&1
RC=$?
rm -f $S/tests/k3n-one.tsv
rmdir $T/machine.lock.d
echo "suite exit $RC"
grep -E '^(SUITE|PASS|FAIL) ' $A/one-$TAG.log | cut -c1-220
for d in $OUT/*/; do
  for f in $d/*.log $d/run-root0.log $d/run-root1.log; do
    [ -s "$f" ] && { echo "--- $f"; head -c 1500 "$f"; echo; }
  done
done 2>/dev/null | head -80
