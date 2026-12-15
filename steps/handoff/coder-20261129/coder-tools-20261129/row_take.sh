#!/bin/bash
# One graph row on a set, with the tool's three route logs kept, and the AFTER block of the logs shown: the canonical
# text of an expectation is the AFTER block when the three routes print the same.
#   bash row_take.sh STAGE TAG OUT NAME SRCDIR PIN_EXIT PIN_RUNS PIN_INTERP [ENTRY]
# SRCDIR holds NAME.lm3 (or NAME.lm2) and NAME.expected (a dummy is enough when only the print is needed).
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
S=$1; TAG=$2; O=$3; N=$4; D=$5; PE=$6; PR=$7; PI=$8; E=$9
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
SRC=$D/$N.lm3
[ -f $SRC ] || SRC=$D/$N.lm2
mkdir -p $O
rm -rf $O/$N
while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done
( cd $S && "$TOOL" 0 entry 0 -- graph-check $R $S $B $S/$TAG-feh01/l2trans.exe $S/$TAG-rt02 $S/$TAG-graph02/graph_trans-prod.exe $O/$N $SRC $D/$N.expected $PE $PR $PI $E > $O/$N.log 2>&1 )
RC=$?
rmdir $T/machine.lock.d
echo "[$TAG] $N: tool exit $RC | $(grep -a 'GRAPH-CHECK' $O/$N.log | awk '{print $2, $4}' | tr '\n' ' ')"
echo "   answers: interp $(grep -a -o 'graph: run answered [0-9]*' $O/$N/interp.log | head -n 1) | native: $(grep -a -o 'graph: run answered [0-9]*\|R0 was stopped[^\n]*\|walk error[^\n]*' $O/$N/native/run.log | head -n 1) | forced: $(grep -a -o 'graph: run answered [0-9]*\|R0 was stopped[^\n]*\|walk error[^\n]*' $O/$N/forced/run.log | head -n 1)"
python C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/after_block.py $O/$N
