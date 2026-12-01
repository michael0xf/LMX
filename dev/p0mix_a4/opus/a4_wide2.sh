#!/bin/bash
# coder: the wide checks of the set of the slice P0/MIX A4 after its publication, in two steps (as for
# A3): the stages are PINNED from the tree at the commit before any later slice touches the tree; the sequence itself
# runs when the machine lock is free.
#   prepare: a copy of the registered stage (the bootstrap quick writes into the stage it is given) and a pure stage
#            made from the copy with the files of the tree in place, the smoke list of the wide runs added.
#   run:     the whole sequence seq05.sh (full list, kernel self-tests, graph set, bootstrap quick, G1 = G2) under the
#            memory watchdog and the machine lock. The lock is held from start to end (about 65 minutes): announce it.
#   bash a4_wide.sh prepare|run
set -u
T=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
R=C:/Nyasha_Planet/LMX
B=$R/build2/coder-grammar-20261127
S=$B/stage-p0a4-02
W=$B/stage-p0a4-02-wide
P=$B/stage-p0a4-02-pure
A=$B/p0mix-a4/a4-02/accept
# opus: stage-g12-1j (whose tests/service-smoke.tsv the earlier wide runs copied) was removed by the cleanup of build2;
# the same role is held by the smoke list the lmx-dev configuration pins as tests/service-smoke.tsv (10 rows, sha
# ffcc9ba2; the A2 follow-up's run read 10 rows too).
SMOKE=$R/build2/codex_fix250generationchain01/sol-m14-field-values-01/tests/codex-w3-generation-smoke10.tsv
SMOKE_SHA=ffcc9ba23313c60d292e03562dc00ed49f1773ad468804202604e6a016f304d2
[ "$(sha256sum "$SMOKE" 2>/dev/null | cut -c1-64)" = "$SMOKE_SHA" ] || { echo "A4-WIDE-REFUSED: the smoke list is not the pinned one"; exit 5; }
FILES="src/l2src/l2_graph_tool.lm2 tools/suite.lm2 inputs.sha256"
[ -d "$S/src" ] || { echo "A4-WIDE-REFUSED: no stage $S"; exit 5; }
[ -f "$SMOKE" ] || { echo "A4-WIDE-REFUSED: no smoke list $SMOKE"; exit 5; }
case "${1:-}" in
prepare)
    [ -e "$W" ] && { echo "A4-WIDE-REFUSED: the copy exists $W"; exit 5; }
    [ -e "$P" ] && { echo "A4-WIDE-REFUSED: the pure stage exists $P"; exit 5; }
    date '+SP %H:%M:%S copy of the stage'
    cp -a "$S" "$W" || { echo "A4-WIDE-REFUSED: the copy"; exit 6; }
    date '+SP %H:%M:%S pure stage'
    python -I "$T/d7_stage.py" "$W" "$P" "$R/selfbuild" $FILES || { echo "A4-WIDE-REFUSED: the pure stage"; exit 6; }
    cp "$SMOKE" "$P/tests/service-smoke.tsv" || { echo "A4-WIDE-REFUSED: the smoke list"; exit 6; }
    echo "pinned: copy $W | pure stage $P ($(ls $P | tr '\n' ' '))"
    same=1
    for f in $FILES; do cmp -s "$P/$f" "$R/selfbuild/$f" || { echo "DIFFERS: $f"; same=0; }; done
    [ $same = 1 ] && echo "the pure stage holds the two sources and the manifest of the tree at this moment"
    date '+SP %H:%M:%S A4 wide stages pinned'
    echo "A4-WIDE-PINNED"
    ;;
run)
    [ -d "$P/src" ] || { echo "A4-WIDE-REFUSED: the pure stage is not pinned $P"; exit 5; }
    [ -e "$A/full.log" ] && { echo "A4-WIDE-REFUSED: receipts of an earlier run are in $A"; exit 5; }
    mkdir -p "$A"
    bash "$T/seq05.sh" "$W" coder-p0a402 "$A" "$B/stage-p0a2-fu-02/coder-p0a2f02-graph02" "$P" "$P/tests/service-smoke.tsv"
    echo "SEQ05-EXIT $?"
    date '+SP %H:%M:%S A4 wide end'
    echo "A4-WIDE-DONE"
    ;;
*)
    echo "usage: bash a4_wide.sh prepare|run"; exit 2
    ;;
esac
