#!/bin/bash
# opus, 2026-11-30: the kernel self-tests (the dyn/graph_* rows and arena_hot_subsequence of the stage's full list) on a
# physical-write candidate of pw_build.sh (build2/opus-lw/stage-LABEL), run by the candidate's own tool. The selftests
# branch of dev/acceptance/a4-wide/gen_accept.sh, as s2_selftests.sh runs it. Under machine.lock.d (one_build.sh);
# nothing is removed.
#   bash pw_selftests.sh LABEL
set -u
LABEL=$1
R=C:/Nyasha_Planet/LMX
CF=$R/build2/codex_fix250generationchain01
B=$CF/cold-candidate48/full48/g2/frontend
W=$R/dev/acceptance/a4-wide
S=$R/build2/opus-lw/stage-$LABEL
TAG=opus-$LABEL
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
RT=$S/$TAG-rt02
A=$R/build2/opus-lw/$LABEL/selftests-run
for p in "$TOOL" "$FE" "$RT/driver.o" "$RT/driver-observe.o"; do [ -e "$p" ] || { echo "SELFTESTS-REFUSED: missing $p"; exit 5; }; done
[ -e "$A" ] && { echo "SELFTESTS-REFUSED: the receipts exist $A"; exit 5; }
LIST=$S/tests/selftests-$TAG.tsv
grep "dyn/graph_\|dyn/arena_hot_subsequence" $S/tests/full-suite.tsv > "$LIST"
echo "rows in the list: $(wc -l < "$LIST") | tool $(sha256sum $TOOL | cut -c1-8) fe $(sha256sum $FE | cut -c1-8) rt $(sha256sum $RT/driver.o | cut -c1-8)"
bash "$W/one_build.sh" "$S" "$TOOL" selftests "$A" -- 0 entry 0 -- suite "$LIST" "$R" "$S" "$B" "$FE" "$RT/driver.o" "$A/selftests" "$RT/driver-observe.o"
RC=$?
echo "kernel self-tests: exit $RC | $(grep -a -E '^SUITE ' $A/selftests.log | tail -n 1 | cut -c1-120)"
exit $RC
