#!/bin/bash
# One machine row of selftest form (machine <file> 7 nf <entry>) on a built set, under the machine lock; the image's
# stdout is looked up in the row's folder. The row file is put into the stage's tests/dyn by the caller.
#   bash machine_row.sh STAGE TAG OUT_DIR ROW_FILE ENTRY
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
S=$1; TAG=$2; A=$3; N=$4; E=$5
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
RT=$S/$TAG-rt02
mkdir -p $A
printf 'machine\tdyn/%s\t7\tnf\t%s\n' "$N" "$E" > $S/tests/coder-one-row.tsv
while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done
( cd $S && "$TOOL" 0 entry 0 -- suite $S/tests/coder-one-row.tsv $R $S $B $FE $RT/driver.o $A $RT/driver-observe.o > $A/suite.log 2>&1 )
RC=$?
rm -f $S/tests/coder-one-row.tsv
rmdir $T/machine.lock.d
echo "[$TAG] $N: suite exit $RC | $(grep -a -E '^(PASS|FAIL|SUITE)' $A/suite.log | cut -c1-160 | tr '\n' ';')"
grep -a -r "input pass" $A 2>/dev/null | cut -c1-200 | head -n 6
