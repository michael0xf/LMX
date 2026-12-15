#!/bin/bash
# opus, 2026-11-29 (Codex LMX-A4-WIDE-RECOVERY-20261129-02, -DEV-REVIEW-20261129-07): coder's seq05.sh from
# steps/handoff/coder-20261129/coder-tools-20261129/, with the paths of the removed infrastructure replaced and the
# answer of every step kept: each RC is printed (FULL-RC, SELFTESTS-RC, GRAPH-SET-RC, GENERATIONS-RC, COMPARE-RC) and
# compared with the answer the base gave (the full list 1 -- its 48 known failures --, every other step 0); an
# unexpected answer stops the sequence at once and is the exit of this script (10 + the number of the step).
# coder: the whole check sequence of a built candidate set (labels TAG-tool01/feh01/rt02 of the stage) in one go,
# each step under the memory watchdog and the machine lock, nothing removed:
#   full list -> kernel self-tests -> graph fixture set (against BASE_GRAPH verdicts) -> bootstrap quick from the
#   candidate set as the base (two whole generations on a pure stage) -> the fixed-point comparison.
#   bash seq05.sh STAGE TAG ACC_DIR BASE_GRAPH_DIR PURE_STAGE SMOKE_LIST
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=C:/Nyasha_Planet/LMX/dev/acceptance/a4-wide
S=$1; TAG=$2; A=$3; BASE=$4; PURE=$5; SMOKE=$6
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
mkdir -p $A
# check STEP_NUMBER LABEL EXPECTED RC: print the RC; stop the sequence on an unexpected one.
check() {
    echo "$2-RC $4"
    if [ "$4" != "$3" ]; then
        echo "SEQ05-STOPPED: $2 answered $4, expected $3"
        date '+SP %H:%M:%S sequence stopped'
        exit $((10 + $1))
    fi
}
date '+SP %H:%M:%S full list start'
bash "$T/gen_accept.sh" "$S" "$TAG" "$A" full
check 1 FULL 1 $?
date '+SP %H:%M:%S selftests start'
bash "$T/gen_accept.sh" "$S" "$TAG" "$A" selftests
check 2 SELFTESTS 0 $?
date '+SP %H:%M:%S graph set start'
bash "$T/graph_set.sh" "$S" "$TAG" "$A/graph" "$BASE" > $A/graph-set.out 2>&1
RC=$?
head -n 12 $A/graph-set.out | cut -c1-200
check 3 GRAPH-SET 0 $RC
date '+SP %H:%M:%S bootstrap quick start'
bash "$T/g12_generations.sh" "$PURE" "$SMOKE" "$A/g12" "$TOOL" "$FE"
check 4 GENERATIONS 0 $?
bash "$T/g12_compare.sh" "$PURE" "$A/g12" "$PURE/selfhost/g2/tool/lmxtool-tool.exe" > $A/g12-compare.out 2>&1
RC=$?
grep -a -E 'same|SAME|DIFFER|differ|difference' $A/g12-compare.out | cut -c1-200 | head -20
check 5 COMPARE 0 $RC
date '+SP %H:%M:%S sequence end'
exit 0
