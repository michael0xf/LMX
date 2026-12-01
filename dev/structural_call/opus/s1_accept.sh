#!/bin/bash
# opus, 2026-11-29: the controls of an S1 candidate (dev/structural_call/opus/DESIGN-STRUCTURAL-CALL.md §0, §4.3) over
# the programs dev/structural_call/opus/s1-controls/. Expectations, written before the run (NAME CODE): a code is the
# value the program sends as its exit; R is a refusal (interp: «run answered N», N != 0, no exit letter; native: the
# binary stops R0 and exits 1 for every expected code). Each native binary is run with its expected code (exit 0) and
# with the next one (non-zero). Interp runs need no lock; the native builds (graph-program) take machine.lock.d.
#   bash s1_accept.sh LABEL
# LABEL is the candidate of s1_build.sh (build2/opus-s1/stage-LABEL).
set -u
LABEL=$1
R=C:/Nyasha_Planet/LMX
CF=$R/build2/codex_fix250generationchain01
TZ=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
LOCK=$TZ/machine.lock.d
B=$CF/cold-candidate48/full48/g2/frontend
S=$R/build2/opus-s1/stage-$LABEL
TAG=opus-$LABEL
T1=$R/build2/opus-s3/stage-s3-01/opus-s301-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
RT=$S/$TAG-rt02
GRAPH=$S/$TAG-graph02/graph_trans-prod.exe
P=$R/dev/structural_call/opus/s1-controls
A=$R/build2/opus-s1/$LABEL/accept
EXPECT="a1_short_before R
a2_path_before 5
a3_short_after 5
a4_code_early R
b1_box 12
c1_detached 11
d1_grandchild 7
e1_inner 64
f1_two_k 12
f1_before R
f1_outer 5
k1_own_name 7
g1_chain 34
h1_self_forward 5
h2_self_recursion 9"
[ -x "$GRAPH" ] || { echo "S1-ACCEPT-REFUSED: no graph tool $GRAPH"; exit 5; }
[ -e "$A" ] && { echo "S1-ACCEPT-REFUSED: the receipts exist $A"; exit 5; }
mkdir -p "$A"
FAIL=0
echo "candidate $LABEL: graph $(sha256sum $GRAPH | cut -c1-16) | fe $(sha256sum $FE | cut -c1-16) | rt $(sha256sum $RT/driver.o | cut -c1-16) | tool $(sha256sum $T1 | cut -c1-8)"
echo "== interp (graph_trans run)"
while read -r name want; do
    "$GRAPH" 0 entry 0 -- run $P/$name.lm2 > $A/$name.run.txt 2>&1
    got=$(grep -o 'l2_eternal_driver: exit [0-9]*' $A/$name.run.txt | grep -o '[0-9]*$' | head -1)
    answered=$(grep -o 'run answered [0-9]*\|build answered [0-9]*' $A/$name.run.txt | head -1)
    if [ "$want" = R ]; then
        ok=$([ -n "$answered" ] && echo PASS || echo FAIL)
    else
        ok=$([ "$got" = "$want" ] && [ -z "$answered" ] && echo PASS || echo FAIL)
    fi
    [ $ok = PASS ] || FAIL=1
    echo "$name: expected $want | exit ${got:-?} ${answered:+| $answered} | $ok"
done <<< "$EXPECT"
echo "== native (graph-program, under the lock)"
if mkdir "$LOCK" 2>/dev/null; then echo "s1 accept $LABEL $$, $(date '+%H:%M:%S')" > "$A.lock.txt"; else
  echo "S1-ACCEPT-REFUSED: machine.lock.d exists"; exit 4
fi
finish() { rm -f "$A.lock.txt"; rmdir "$LOCK" 2>/dev/null; echo "lock released $(date '+%H:%M:%S')"; }
trap finish EXIT
while read -r name want; do
    OUT=$A/native/$name
    "$T1" 0 entry 0 -- graph-program $R $S $B $FE $RT $GRAPH $P/$name.lm2 $OUT > $A/$name.build.log 2>&1
    rc=$?
    if [ $rc != 0 ]; then echo "$name: graph-program exit $rc | $(tail -n 1 $A/$name.build.log) | FAIL"; FAIL=1; continue; fi
    exe=$(sha256sum $OUT/p-prod.exe | cut -c1-16)
    if [ "$want" = R ]; then
        (cd "$OUT" && ./p-prod.exe 0 entry 0 > run.log 2>&1); r0=$?
        stopped=$(grep -c 'R0 was stopped' $OUT/run.log)
        ok=$([ $r0 != 0 ] && [ "$stopped" != 0 ] && echo PASS || echo FAIL)
        echo "$name: p-prod.exe $exe | entry 0: exit $r0, «R0 was stopped» $stopped | $ok"
    else
        (cd "$OUT" && ./p-prod.exe 0 entry $want > run.log 2>&1); r1=$?
        (cd "$OUT" && ./p-prod.exe 0 entry $((want + 1)) > run-wrong.log 2>&1); r2=$?
        ok=$([ $r1 = 0 ] && [ $r2 != 0 ] && echo PASS || echo FAIL)
        echo "$name: p-prod.exe $exe | entry $want: exit $r1 | entry $((want + 1)): exit $r2 | $ok"
    fi
    [ $ok = PASS ] || FAIL=1
done <<< "$EXPECT"
echo "S1-ACCEPT $([ $FAIL = 0 ] && echo PASS || echo FAIL) $(date '+%H:%M:%S')"
exit $FAIL
