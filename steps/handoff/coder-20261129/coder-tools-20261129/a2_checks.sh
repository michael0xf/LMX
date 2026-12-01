#!/bin/bash
# coder: the checks of the slice P0/MIX A2 (the sequential input with `need more`) against its base set. Light
# producers only (no build): the machine lock is not taken.
#   bash a2_checks.sh STAGE TAG ACC_DIR BASE_STAGE BASE_TAG
#   1 parser-suite of the candidate with the expectations of the tree (the 21 cases of the slice among them), and of
#     the base with the expectations before the slice (95fde1f01)                      2 parser-bounds, both
#   3 the corpus whole, base against candidate                4 the own sources and docs, base against candidate
#   5 the 26 probes of slice 1a and the ledgers of the bounded forms                   6 the hosted frontend sweep
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
R=C:/Nyasha_Planet/LMX
B=$R/build2/coder-grammar-20261127
S=$1; TAG=$2; A=$3; BS=$4; BT=$5
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
GRAPH=$S/$TAG-graph02/graph_trans-prod.exe
BTOOL=$BS/$BT-tool01/lmxtool-tool.exe
BGRAPH=$BS/$BT-graph02/graph_trans-prod.exe
EXP=$R/tests/parser/current/expectations.json
EXPB=$A/expectations-before-the-slice.json
CORPUS=$R/tests/parser/current
for p in "$TOOL" "$GRAPH" "$BTOOL" "$BGRAPH" "$EXP"; do [ -e "$p" ] || { echo "A2-REFUSED: missing $p"; exit 5; }; done
mkdir -p $A/light
cd $A/light
git -C $R show 95fde1f01:tests/parser/current/expectations.json > $EXPB || { echo "A2-REFUSED: the expectations before the slice"; exit 5; }
date '+%H:%M:%S A2 checks start'
"$TOOL" 0 entry 0 -- parser-suite "$R" "$GRAPH" "$EXP" "$A/light/ps-candidate" > ps-candidate.out 2>&1
echo "parser-suite candidate: exit $? | $(grep -a -E '^PARSER-SUITE' ps-candidate.out | tail -n 1)"
"$BTOOL" 0 entry 0 -- parser-suite "$R" "$BGRAPH" "$EXPB" "$A/light/ps-base" > ps-base.out 2>&1
echo "parser-suite base:      exit $? | $(grep -a -E '^PARSER-SUITE' ps-base.out | tail -n 1)"
"$TOOL" 0 entry 0 -- parser-bounds "$R" "$GRAPH" "$EXPB" "$A/light/pb-candidate" > pb-candidate.out 2>&1
echo "parser-bounds candidate: exit $? | $(grep -a -E '^PARSER-BOUNDS' pb-candidate.out | tail -n 1)"
"$BTOOL" 0 entry 0 -- parser-bounds "$R" "$BGRAPH" "$EXPB" "$A/light/pb-base" > pb-base.out 2>&1
echo "parser-bounds base:      exit $? | $(grep -a -E '^PARSER-BOUNDS' pb-base.out | tail -n 1)"
python -I "$T/p0_same.py" "$BGRAPH" "$GRAPH" "$CORPUS" "$EXPB" > p0-same.out 2>&1
echo "corpus: $(tail -n 1 p0-same.out) | different lines: $(grep -c '^DIFFERENT' p0-same.out)"
grep -a -A 2 '^DIFFERENT' p0-same.out | head -n 12 | cut -c1-300
python -I "$T/p0_same_tree.py" "$BGRAPH" "$GRAPH" "$R/selfbuild/src" "$R/selfbuild/tools" "$R/selfbuild/tests" "$R/tests/parser" > tree-same.out 2>&1
echo "own sources: $(tail -n 1 tree-same.out) | different lines: $(grep -c '^DIFFERENT' tree-same.out)"
grep -a -A 2 '^DIFFERENT' tree-same.out | head -n 12 | cut -c1-300
python -I "$T/p0_same_tree.py" "$BGRAPH" "$GRAPH" "$R/docs" > tree-same-docs.out 2>&1
echo "docs sources: $(tail -n 1 tree-same-docs.out) | different lines: $(grep -c '^DIFFERENT' tree-same-docs.out)"
grep -a -A 2 '^DIFFERENT' tree-same-docs.out | head -n 12 | cut -c1-300
python -I "$T/probe_pairs.py" "$BGRAPH" "$GRAPH" "$B/g1a-01/smoke/probes-a" "$B/g1a-01/smoke/probes-b" > probes.out 2>&1
echo "probes: $(tail -n 1 probes.out)"; grep -a -A 1 '^DIFFERENT' probes.out | cut -c1-240
python -I "$T/bounds_diff.py" "$BGRAPH" "$GRAPH" "$CORPUS" "$EXPB" > bounds-diff.out 2>&1
echo "ledgers: $(tail -n 1 bounds-diff.out)"
python -I "$B/p1-01/p1_hosted_sweep.py" "$BS" "$BT" "$S" "$TAG" "$A/hosted" > hosted-sweep.out 2>&1
tail -n 1 $A/light/hosted-sweep.out | cut -c1-240
date '+%H:%M:%S A2 checks end'
echo "A2-CHECKS-DONE"
