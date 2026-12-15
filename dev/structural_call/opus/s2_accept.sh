#!/bin/bash
# opus, 2026-11-29: the controls of an S2 candidate (dev/structural_call/opus/DESIGN-STRUCTURAL-CALL.md §5; Fable,
# sections 21-23 of his review): the S1 controls (dev/structural_call/opus/s1-controls/, their S1 expectations) and the S2
# controls (dev/structural_call/opus/s2-controls/). Expectations, written before the run (DIR NAME CODE): a code is the
# value the program sends as its exit; R is a refusal (interp: "run answered N", N != 0, no exit letter; native: the
# binary stops R0 and exits 1); T is judged by the trace alone (v1: the exit depends on the caller-frame debt of section
# 8), its exit is recorded; v2 is judged so too (Fable, FABLE-OPUS-S2-V2-ROUTE-20261129-01: its answer comes from the
# caller's frame, the binding-step debt), and the pair v4/v4t shows the S2 bound by the exit code. Each native binary with an expected code is run with that code (exit 0) and with the next one
# (non-zero). Interp runs need no lock; the native builds (graph-program) take machine.lock.d.
#   bash s2_accept.sh LABEL [RECEIPTS]
# LABEL is the candidate of s2_build.sh (build2/opus-s2/stage-LABEL).
set -u
LABEL=$1
R=C:/Nyasha_Planet/LMX
CF=$R/build2/codex_fix250generationchain01
TZ=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
LOCK=$TZ/machine.lock.d
B=$CF/cold-candidate48/full48/g2/frontend
S=$R/build2/opus-s2/stage-$LABEL
TAG=opus-$LABEL
T1=$R/build2/opus-s3/stage-s3-01/opus-s301-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
RT=$S/$TAG-rt02
GRAPH=$S/$TAG-graph02/graph_trans-prod.exe
C=$R/dev/structural_call/opus
A=$R/build2/opus-s2/$LABEL/${2:-accept}
EXPECT="s1-controls a1_short_before R
s1-controls a2_path_before 5
s1-controls a3_short_after 5
s1-controls a4_code_early R
s1-controls b1_box 12
s1-controls c1_detached 11
s1-controls d1_grandchild 7
s1-controls e1_inner 64
s1-controls f1_two_k 12
s1-controls f1_before R
s1-controls f1_outer 5
s1-controls k1_own_name 7
s1-controls g1_chain 34
s1-controls h1_self_forward 5
s1-controls h2_self_recursion 9
s2-controls z1_bare_const 7
s2-controls z2_bare_plain 7
s2-controls p1_path_no_field R
s2-controls p2_path_const R
s2-controls ptr_const R
s2-controls ptr_positive 7
s2-controls call2_args 251
s2-controls v1_later_in_record T
s2-controls v2_later_after T
s2-controls v2t_later_before 7
s2-controls v3_shadow_in_record 2
s2-controls stmt_named_const 12
s2-controls stmt_named_plain 12
s2-controls stmt_bare_const 12
s2-controls v4_caller_other_data R
s2-controls v4t_caller_other_data_before 7
s2-controls c2_detached_actual R
s2-controls c2t_detached_bare 12
s2-controls c3_extra_actual R
s2-controls c4_more_actuals R"
[ -x "$GRAPH" ] || { echo "S2-ACCEPT-REFUSED: no graph tool $GRAPH"; exit 5; }
[ -e "$A" ] && { echo "S2-ACCEPT-REFUSED: the receipts exist $A"; exit 5; }
mkdir -p "$A"
FAIL=0
echo "candidate $LABEL: graph $(sha256sum $GRAPH | cut -c1-16) | fe $(sha256sum $FE | cut -c1-16) | rt $(sha256sum $RT/driver.o | cut -c1-16) | tool $(sha256sum $T1 | cut -c1-8)"
echo "== interp (graph_trans run)"
while read -r dir name want; do
    "$GRAPH" 0 entry 0 -- run $C/$dir/$name.lm2 > $A/$name.run.txt 2>&1
    got=$(grep -o 'l2_eternal_driver: exit [0-9]*' $A/$name.run.txt | grep -o '[0-9]*$' | head -1)
    answered=$(grep -o 'run answered [0-9]*\|build answered [0-9]*' $A/$name.run.txt | head -1)
    case $want in
        R) ok=$([ -n "$answered" ] && echo PASS || echo FAIL) ;;
        T) ok=TRACE ;;
        *) ok=$([ "$got" = "$want" ] && [ -z "$answered" ] && echo PASS || echo FAIL) ;;
    esac
    [ $ok = FAIL ] && FAIL=1
    echo "$name: expected $want | exit ${got:-?} ${answered:+| $answered} | $ok"
done <<< "$EXPECT"
echo "== native (graph-program, under the lock)"
if mkdir "$LOCK" 2>/dev/null; then echo "s2 accept $LABEL $$, $(date '+%H:%M:%S')" > "$A.lock.txt"; else
  echo "S2-ACCEPT-REFUSED: machine.lock.d exists"; exit 4
fi
finish() { rm -f "$A.lock.txt"; rmdir "$LOCK" 2>/dev/null; echo "lock released $(date '+%H:%M:%S')"; }
trap finish EXIT
while read -r dir name want; do
    OUT=$A/native/$name
    "$T1" 0 entry 0 -- graph-program $R $S $B $FE $RT $GRAPH $C/$dir/$name.lm2 $OUT > $A/$name.build.log 2>&1
    rc=$?
    if [ $rc != 0 ]; then echo "$name: graph-program exit $rc | $(tail -n 1 $A/$name.build.log) | FAIL"; FAIL=1; continue; fi
    exe=$(sha256sum $OUT/p-prod.exe | cut -c1-16)
    case $want in
        R|T)
            (cd "$OUT" && ./p-prod.exe 0 entry 0 > run.log 2>&1); r0=$?
            stopped=$(grep -c 'R0 was stopped' $OUT/run.log)
            if [ $want = R ]; then ok=$([ $r0 != 0 ] && [ "$stopped" != 0 ] && echo PASS || echo FAIL); else ok=TRACE; fi
            echo "$name: p-prod.exe $exe | entry 0: exit $r0, 'R0 was stopped' $stopped | $ok" ;;
        *)
            (cd "$OUT" && ./p-prod.exe 0 entry $want > run.log 2>&1); r1=$?
            (cd "$OUT" && ./p-prod.exe 0 entry $((want + 1)) > run-wrong.log 2>&1); r2=$?
            ok=$([ $r1 = 0 ] && [ $r2 != 0 ] && echo PASS || echo FAIL)
            echo "$name: p-prod.exe $exe | entry $want: exit $r1 | entry $((want + 1)): exit $r2 | $ok" ;;
    esac
    [ $ok = FAIL ] && FAIL=1
done <<< "$EXPECT"
echo "S2-ACCEPT $([ $FAIL = 0 ] && echo PASS || echo FAIL) $(date '+%H:%M:%S')"
exit $FAIL
