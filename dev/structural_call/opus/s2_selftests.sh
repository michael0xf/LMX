#!/bin/bash
# opus, 2026-11-29: the kernel self-tests (the dyn/graph_* rows and arena_hot_subsequence of the stage's full list) on a
# candidate of s2_build.sh (build2/opus-s2/stage-LABEL): the S2 candidate, or the counter build of the accepted S1 kernel
# (Fable, section 23.4). The selftests branch of dev/acceptance/a4-wide/gen_accept.sh with the tool given apart: the
# candidates of s2_build.sh are built by the accepted S3 tool, which the stage does not hold. Under machine.lock.d
# (one_build.sh); nothing is removed.
#   bash s2_selftests.sh LABEL
set -u
LABEL=$1
R=C:/Nyasha_Planet/LMX
CF=$R/build2/codex_fix250generationchain01
B=$CF/cold-candidate48/full48/g2/frontend
W=$R/dev/acceptance/a4-wide
S=$R/build2/opus-s2/stage-$LABEL
TAG=opus-$LABEL
TOOL=$R/build2/opus-s3/stage-s3-01/opus-s301-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
RT=$S/$TAG-rt02
A=$R/build2/opus-s2/$LABEL/selftests-run
for p in "$TOOL" "$FE" "$RT/driver.o" "$RT/driver-observe.o"; do [ -e "$p" ] || { echo "SELFTESTS-REFUSED: missing $p"; exit 5; }; done
[ -e "$A" ] && { echo "SELFTESTS-REFUSED: the receipts exist $A"; exit 5; }
LIST=$S/tests/selftests-$TAG.tsv
grep "dyn/graph_\|dyn/arena_hot_subsequence" $S/tests/full-suite.tsv > "$LIST"
echo "rows in the list: $(wc -l < "$LIST") | tool $(sha256sum $TOOL | cut -c1-8) fe $(sha256sum $FE | cut -c1-8) rt $(sha256sum $RT/driver.o | cut -c1-8)"
bash "$W/one_build.sh" "$S" "$TOOL" selftests "$A" -- 0 entry 0 -- suite "$LIST" "$R" "$S" "$B" "$FE" "$RT/driver.o" "$A/selftests" "$RT/driver-observe.o"
RC=$?
echo "kernel self-tests: exit $RC | $(grep -a -E '^SUITE ' $A/selftests.log | tail -n 1 | cut -c1-120)"
exit $RC
