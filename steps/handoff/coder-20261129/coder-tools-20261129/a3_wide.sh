#!/bin/bash
# coder: the wide checks of the set of the slice P0/MIX A3 after its publication, in two steps (Sol,
# SOL-CODER-P0MIX-A3-FOLLOWUP-ORDER-20261128): the stages are PINNED from the tree at the commit before any later
# slice touches the tree; the sequence itself runs when the machine lock is free.
#   prepare: a copy of the registered stage (the bootstrap quick writes into the stage it is given) and a pure stage
#            made from the copy with the files of the tree in place, the smoke list of the wide runs added.
#   run:     the whole sequence seq05.sh (full list, kernel self-tests, graph set, bootstrap quick, G1 = G2) under the
#            memory watchdog and the machine lock. The lock is held from start to end (about 65 minutes): announce it.
#   bash a3_wide.sh prepare|run
set -u
T=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
R=C:/Nyasha_Planet/LMX
B=$R/build2/coder-grammar-20261127
S=$B/stage-p0a3-03
W=$B/stage-p0a3-03-wide
P=$B/stage-p0a3-03-pure
A=$B/p0mix-a3/a3-03/accept
SMOKE=$B/stage-g12-1j/tests/service-smoke.tsv
[ -d "$S/src" ] || { echo "A3-WIDE-REFUSED: no stage $S"; exit 5; }
[ -f "$SMOKE" ] || { echo "A3-WIDE-REFUSED: no smoke list $SMOKE"; exit 5; }
case "${1:-}" in
prepare)
    [ -e "$W" ] && { echo "A3-WIDE-REFUSED: the copy exists $W"; exit 5; }
    [ -e "$P" ] && { echo "A3-WIDE-REFUSED: the pure stage exists $P"; exit 5; }
    date '+SP %H:%M:%S copy of the stage'
    cp -a "$S" "$W" || { echo "A3-WIDE-REFUSED: the copy"; exit 6; }
    date '+SP %H:%M:%S pure stage'
    python -I "$T/d7_stage.py" "$W" "$P" "$R/selfbuild" src/l2src/p0_parser.lm2 src/l2src/p0_scan.lm2 tools/build.lm2 inputs.sha256 || { echo "A3-WIDE-REFUSED: the pure stage"; exit 6; }
    cp "$SMOKE" "$P/tests/service-smoke.tsv" || { echo "A3-WIDE-REFUSED: the smoke list"; exit 6; }
    echo "pinned: copy $W | pure stage $P ($(ls $P | tr '\n' ' '))"
    cmp "$P/src/l2src/p0_scan.lm2" "$R/selfbuild/src/l2src/p0_scan.lm2" && cmp "$P/src/l2src/p0_parser.lm2" "$R/selfbuild/src/l2src/p0_parser.lm2" && cmp "$P/inputs.sha256" "$R/selfbuild/inputs.sha256" && echo "the pure stage holds the three sources and the manifest of the tree at this moment"
    date '+SP %H:%M:%S A3 wide stages pinned'
    echo "A3-WIDE-PINNED"
    ;;
run)
    [ -d "$P/src" ] || { echo "A3-WIDE-REFUSED: the pure stage is not pinned $P"; exit 5; }
    [ -e "$A/full.log" ] && { echo "A3-WIDE-REFUSED: receipts of an earlier run are in $A"; exit 5; }
    mkdir -p "$A"
    bash "$T/seq05.sh" "$W" coder-p0a303 "$A" "$B/stage-p0a2-05/coder-p0a205-graph02" "$P" "$P/tests/service-smoke.tsv"
    echo "SEQ05-EXIT $?"
    date '+SP %H:%M:%S A3 wide end'
    echo "A3-WIDE-DONE"
    ;;
*)
    echo "usage: bash a3_wide.sh prepare|run"; exit 2
    ;;
esac
