#!/bin/bash
# coder: the parser checks of a slice candidate against its base set in one go. Light producers only (one Graph
# launch at a time, no build): the machine lock is not taken. Each step prints one receipt line; nothing is removed.
#   bash g1a_light.sh STAGE TAG ACC_DIR BASE_STAGE BASE_TAG
#   1 parser-suite, candidate and base (control with the new cases)   2 parser-bounds, candidate and base
#   3 the corpus, base against candidate (`p0 FILE`, `flags`, `nodes`)   4 the two probe sets of the slice
#   5 the ledgers of the bounded forms, base against candidate           6 the generated L1 of every module, tags folded
S=$1; TAG=$2; A=$3; BS=$4; BT=$5
R=C:/Nyasha_Planet/LMX
T=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
B=$R/build2/coder-grammar-20261127
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
GRAPH=$S/$TAG-graph02/graph_trans-prod.exe
BTOOL=$BS/$BT-tool01/lmxtool-tool.exe
BGRAPH=$BS/$BT-graph02/graph_trans-prod.exe
EXP=$R/tests/parser/current/expectations.json
CORPUS=$R/tests/parser/current
for p in "$TOOL" "$GRAPH" "$BTOOL" "$BGRAPH" "$EXP"; do [ -e "$p" ] || { echo "LIGHT-REFUSED: missing $p"; exit 5; }; done
mkdir -p $A/light
cd $A/light
date '+%H:%M:%S light checks start'
"$TOOL" 0 entry 0 -- parser-suite "$R" "$GRAPH" "$EXP" "$A/light/ps-candidate" > ps-candidate.out 2>&1
echo "parser-suite candidate: exit $? | $(grep -a -E '^PARSER-SUITE' ps-candidate.out | tail -n 1)"
"$BTOOL" 0 entry 0 -- parser-suite "$R" "$BGRAPH" "$EXP" "$A/light/ps-base" > ps-base.out 2>&1
echo "parser-suite base:      exit $? | $(grep -a -E '^PARSER-SUITE' ps-base.out | tail -n 1)"
"$TOOL" 0 entry 0 -- parser-bounds "$R" "$GRAPH" "$EXP" "$A/light/pb-candidate" > pb-candidate.out 2>&1
echo "parser-bounds candidate: exit $? | $(grep -a -E '^PARSER-BOUNDS' pb-candidate.out | tail -n 1)"
"$BTOOL" 0 entry 0 -- parser-bounds "$R" "$BGRAPH" "$EXP" "$A/light/pb-base" > pb-base.out 2>&1
echo "parser-bounds base:      exit $? | $(grep -a -E '^PARSER-BOUNDS' pb-base.out | tail -n 1)"
python -I "$T/p0_same.py" "$BGRAPH" "$GRAPH" "$CORPUS" "$EXP" > p0-same.out 2>&1
echo "corpus: $(tail -n 1 p0-same.out) | different lines: $(grep -c '^DIFFERENT' p0-same.out)"
python -I "$T/p0_same_tree.py" "$BGRAPH" "$GRAPH" "$R/selfbuild/src" "$R/selfbuild/tools" "$R/selfbuild/tests" "$R/tests/parser" > tree-same.out 2>&1
echo "own sources: $(tail -n 1 tree-same.out) | different lines: $(grep -c '^DIFFERENT' tree-same.out)"; grep -a -A 2 '^DIFFERENT' tree-same.out | head -n 12 | cut -c1-300
python -I "$T/p0_same_tree.py" "$BGRAPH" "$GRAPH" "$R/docs" > tree-same-docs.out 2>&1
echo "docs sources: $(tail -n 1 tree-same-docs.out) | different lines: $(grep -c '^DIFFERENT' tree-same-docs.out)"; grep -a -A 2 '^DIFFERENT' tree-same-docs.out | head -n 12 | cut -c1-300
# the 26 probe sources with the expectations written before the first run (gen-05/slice1a-probes*, kept in g1a-01/smoke)
python -I "$T/probe_pairs.py" "$BGRAPH" "$GRAPH" "$B/g1a-01/smoke/probes-a" "$B/g1a-01/smoke/probes-b" > probes.out 2>&1
echo "probes: $(tail -n 1 probes.out)"; grep -a -A 1 '^DIFFERENT' probes.out | cut -c1-240
python -I "$T/bounds_diff.py" "$BGRAPH" "$GRAPH" "$CORPUS" "$EXP" > bounds-diff.out 2>&1
echo "ledgers: $(tail -n 1 bounds-diff.out)"
date '+%H:%M:%S light checks end'
