#!/bin/bash
# Run machine rows (kernel self-tests) by `suite` on the set of the K3n part 2, under the machine lock.
#   bash k3n2_one_test.sh TAG LIST_ROWS   (LIST_ROWS: TSV lines "machine<TAB>path<TAB>7<TAB>nf<TAB>fn", or a file)
# Prints the verdict lines. Output: k3n2-accept01/TAG
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
SET=${SET:-candidate}
case $SET in
  candidate) S=$CF/coder-k3n2-build-01; L=coder-k3n2 ;;
  base)     S=$CF/coder-k3n-build-01;   L=coder-k3n-r2 ;;
esac
A=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/k3n2-accept01
TAG=$1; ROWS=$2
OUT=$A/$TAG
if ! mkdir $T/machine.lock.d 2>/dev/null; then echo "LOCKED: another producer holds the machine"; exit 4; fi
if [ -f "$ROWS" ]; then cp "$ROWS" $S/tests/k3n2-one.tsv; else printf "$ROWS\n" > $S/tests/k3n2-one.tsv; fi
cp $S/tests/k3n2-one.tsv $A/$TAG.tsv
rm -rf $OUT
cd $S
$S/$L-tool01/lmxtool-tool.exe 0 entry 0 -- suite $S/tests/k3n2-one.tsv C:/Nyasha_Planet/LMX $S $CF/cold-candidate48/full48/g2/frontend $S/$L-feh01/l2trans.exe $S/$L-rt02/driver.o $OUT $S/$L-rt02/driver-observe.o > $A/$TAG.log 2>&1
RC=$?
rm -f $S/tests/k3n2-one.tsv
rmdir $T/machine.lock.d
echo "suite exit $RC"
grep -E '^(SUITE|PASS|FAIL) ' $A/$TAG.log | grep -v ': built' | cut -c1-200
for d in $OUT/*-native $OUT/*-forced; do
  [ -d "$d" ] || continue
  for r in root0 root1; do
    f=$d/run-$r.log
    [ -s "$f" ] && { echo "--- $(basename $d) $r"; grep -v '^\. ' "$f" | head -6 | cut -c1-300; }
  done
done 2>/dev/null | head -60
