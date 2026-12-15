#!/bin/bash
# opus, 2026-11-29: the acceptance of the S3 candidate (the tool with graph-program, built by s3_build.sh). Under the
# common machine.lock.d. Expectations written before the run:
#   - graph-program builds f1_literal.lm2 and f6_arithmetic.lm2 (Sonnet's route-B probes, `send: exit` with 7 and with
#     `code + 4` at `code 3`) into OUT/p-prod.exe, exit 0, with record.txt holding the steps and the hashes;
#   - each binary: `p-prod.exe 0 entry 7` exits 0 (the driver's expected code matches), `0 entry 6` exits non-zero;
#   - graph-program into an OUT that already holds record.txt refuses (exit 1);
#   - the usage line of the new tool names graph-program.
#   bash s3_accept.sh
set -u
R=C:/Nyasha_Planet/LMX
CF=$R/build2/codex_fix250generationchain01
TZ=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
LOCK=$TZ/machine.lock.d
B=$CF/cold-candidate48/full48/g2/frontend
BASE=$R/build2/coder-grammar-20261127/stage-p0a4-02
FE=$BASE/coder-p0a402-feh01/l2trans.exe
RT=$BASE/coder-p0a402-rt02
GRAPH=$BASE/coder-p0a402-graph02/graph_trans-prod.exe
S=$R/build2/opus-s3/stage-s3-01
T1=$S/opus-s301-tool01/lmxtool-tool.exe
A=$R/build2/opus-s3/s3-01/accept
P=$R/dev/structural_call/sonnet/forms/route-b2
[ -x "$T1" ] || { echo "S3-ACCEPT-REFUSED: no new tool $T1"; exit 5; }
[ -e "$A" ] && { echo "S3-ACCEPT-REFUSED: the receipts exist $A"; exit 5; }
mkdir -p "$A"
if mkdir "$LOCK" 2>/dev/null; then echo "s3 accept $$, $(date '+%H:%M:%S')" > "$A.lock.txt"; else
  echo "S3-ACCEPT-REFUSED: machine.lock.d exists"; exit 4
fi
finish() { rm -f "$A.lock.txt"; rmdir "$LOCK" 2>/dev/null; echo "lock released $(date '+%H:%M:%S')"; }
trap finish EXIT
FAIL=0
echo "tool: $(sha256sum $T1 | cut -c1-16) | graph $(sha256sum $GRAPH | cut -c1-8) | fe $(sha256sum $FE | cut -c1-8) | rt $(sha256sum $RT/driver.o | cut -c1-8)"
for name in f1_literal f6_arithmetic; do
    OUT=$A/$name
    "$T1" 0 entry 0 -- graph-program $R $S $B $FE $RT $GRAPH $P/$name.lm2 $OUT > $A/$name.build.log 2>&1
    rc=$?
    echo "$name: graph-program exit $rc | $(tail -n 1 $A/$name.build.log)"
    [ $rc = 0 ] || { FAIL=1; continue; }
    echo "  record: $(grep -c '' $OUT/record.txt) lines; p-prod.exe $(sha256sum $OUT/p-prod.exe | cut -c1-16)"
    (cd "$OUT" && ./p-prod.exe 0 entry 7 > run7.log 2>&1); r7=$?
    (cd "$OUT" && ./p-prod.exe 0 entry 6 > run6.log 2>&1); r6=$?
    echo "  run 0 entry 7: exit $r7 (expected 0) | 0 entry 6: exit $r6 (expected non-zero)"
    [ $r7 = 0 ] && [ $r6 != 0 ] || FAIL=1
done
"$T1" 0 entry 0 -- graph-program $R $S $B $FE $RT $GRAPH $P/f1_literal.lm2 $A/f1_literal > $A/again.log 2>&1
rc=$?
echo "again into the same OUT: exit $rc (expected 1) | $(tail -n 1 $A/again.log)"
[ $rc = 1 ] || FAIL=1
"$T1" 0 entry 0 -- no-such-command > $A/usage.log 2>&1
grep -q "graph-program REPO STAGE BASE FRONTEND RUNTIME-DIR GRAPH-EXE SOURCE OUT" $A/usage.log && echo "usage names graph-program" || { echo "usage lacks graph-program"; FAIL=1; }
echo "S3-ACCEPT $([ $FAIL = 0 ] && echo PASS || echo FAIL) $(date '+%H:%M:%S')"
exit $FAIL
