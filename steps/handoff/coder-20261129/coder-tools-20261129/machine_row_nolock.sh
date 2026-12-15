#!/bin/bash
# coder: one machine row of selftest form on a built set WITHOUT the machine lock (a light run of about ten seconds;
# for a single question while a wide run holds the lock). The row file is copied into the stage's tests/dyn and removed
# after the run.
#   timeout 200 bash machine_row_nolock.sh STAGE TAG OUT_DIR ROW_FILE ENTRY
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
S=$1; TAG=$2; A=$3; N=$4; E=$5
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
RT=$S/$TAG-rt02
BASE=$(basename "$N")
mkdir -p $A
cp "$N" $S/tests/dyn/$BASE
printf 'machine\tdyn/%s\t7\tnf\t%s\n' "$BASE" "$E" > $S/tests/coder-one-row.tsv
( cd $S && "$TOOL" 0 entry 0 -- suite $S/tests/coder-one-row.tsv $R $S $B $FE $RT/driver.o $A $RT/driver-observe.o > $A/suite.log 2>&1 )
RC=$?
rm -f $S/tests/coder-one-row.tsv $S/tests/dyn/$BASE
echo "[$TAG] $BASE: suite exit $RC | $(grep -a -E '^(PASS|FAIL|SUITE)' $A/suite.log | cut -c1-110 | tr '\n' ';')"
grep -a -h 'seen after\|l2trans error' -r $A 2>/dev/null | head -n 4 | cut -c1-200
