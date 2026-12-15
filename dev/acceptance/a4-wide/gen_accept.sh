#!/bin/bash
# opus, 2026-11-29 (LMX-A4-WIDE-RECOVERY-20261129-02, LMX-A4-WIDE-SOURCES-IN-DEV-20261129-04): a copy of coder's script
# from steps/handoff/coder-20261129/coder-tools-20261129/, changed only in the paths of the removed infrastructure.
# coder: the suite checks of a built candidate set (the labels TAG-tool01, TAG-feh01, TAG-rt02 of the stage), each
# one under the memory watchdog and the machine lock (one_build.sh); nothing is removed.
#   bash gen_accept.sh STAGE TAG ACC_DIR full|selftests
#   full       the full list tests/full-suite.tsv of the stage
#   selftests  the kernel self-tests: the dyn/graph_* rows and arena_hot_subsequence of the full list (the list is
#              written into the stage's tests/ under the name of the run and stays)
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=C:/Nyasha_Planet/LMX/dev/acceptance/a4-wide
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
S=$1; TAG=$2; A=$3; WHAT=$4
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
RT=$S/$TAG-rt02
for p in "$TOOL" "$FE" "$RT/driver.o" "$RT/driver-observe.o"; do [ -e "$p" ] || { echo "GEN-REFUSED: missing $p"; exit 5; }; done
mkdir -p $A
case $WHAT in
  full)
    bash "$T/one_build.sh" "$S" "$TOOL" full "$A" -- 0 entry 0 -- suite "$S/tests/full-suite.tsv" "$R" "$S" "$B" "$FE" "$RT/driver.o" "$A/full" "$RT/driver-observe.o"
    RC=$?
    echo "full list: exit $RC | $(grep -a -E '^SUITE ' $A/full.log | tail -n 1 | cut -c1-120)"
    ;;
  selftests)
    LIST=$S/tests/selftests-$TAG.tsv
    # opus (Codex -DEV-REVIEW-20261129-07): the list is cut from the pinned stage's own full list, not the changing tree.
    grep "dyn/graph_\|dyn/arena_hot_subsequence" $S/tests/full-suite.tsv > "$LIST"
    echo "rows in the list: $(wc -l < "$LIST")"
    bash "$T/one_build.sh" "$S" "$TOOL" selftests "$A" -- 0 entry 0 -- suite "$LIST" "$R" "$S" "$B" "$FE" "$RT/driver.o" "$A/selftests" "$RT/driver-observe.o"
    RC=$?
    echo "kernel self-tests: exit $RC | $(grep -a -E '^SUITE ' $A/selftests.log | tail -n 1 | cut -c1-120)"
    ;;
  *) echo "unknown check: $WHAT"; exit 2;;
esac
exit $RC
