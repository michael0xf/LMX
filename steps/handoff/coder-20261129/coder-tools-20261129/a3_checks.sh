#!/bin/bash
# coder: the checks of the slice P0/MIX A3 (`py.*` by the boundaries of `c.*`; the empty tail refused for both prefixes)
# against its base set. Light producers only (no build): the machine lock is not taken.
#   bash a3_checks.sh STAGE TAG ACC_DIR BASE_STAGE BASE_TAG
#   1 parser-suite of the candidate with the expectations of the tree (664 cases: the 34 of the slice among them), and of
#     the base with the expectations before the slice (9d0dbf6db: 630)                      2 parser-bounds, both
#   3 the corpus whole by its cases (the expectations before the slice), base against candidate
#   4 every source under the own roots and under docs, base against candidate: a difference must be a shift of the
#     slice named before (a3_same_tree.py with a3_predict.py)                           5 the paired control of the slice
#   6 the corpus of tests/parser in parts (the property of A2 stays)                   7 probes, ledgers, hosted sweep
# Every line ends by the exit of the producer that wrote it: a producer that did not end is not a passed check. A process
# that did not start (an NT status, no byte on a stream) is no verdict in any comparison: the scripts start it once more
# and stop at a second failure (NOT READ) -- two processes that did not start are never counted as one answer.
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
# The bounds are taken on the expectations that hold no case of the reading in parts (the file before the slice A2):
# parser-bounds asks the bounds of every case whose expected exit is 0, and the 12 refused cases of `parts` would be
# counted as failed for both producers alike.
EXPB2=$A/expectations-without-parts.json
CORPUS=$R/tests/parser/current
PREDICT=$B/p0mix-a3/predict.tsv
for p in "$TOOL" "$GRAPH" "$BTOOL" "$BGRAPH" "$EXP" "$PREDICT"; do [ -e "$p" ] || { echo "A3-REFUSED: missing $p"; exit 5; }; done
mkdir -p $A/light
# The suite and bounds tools write into a NEW directory only (an existing one: exit 1, no line of the suite): the
# receipts of an earlier run must be moved away by hand, never overwritten by this script.
for d in ps-candidate ps-base pb-candidate pb-base; do
    [ -e "$A/light/$d" ] && { echo "A3-REFUSED: the receipts of an earlier run are in $A/light/$d; move them away first"; exit 5; }
done
cd $A/light
git -C $R show 9d0dbf6db:tests/parser/current/expectations.json > $EXPB || { echo "A3-REFUSED: the expectations before the slice"; exit 5; }
git -C $R show 95fde1f01:tests/parser/current/expectations.json > $EXPB2 || { echo "A3-REFUSED: the expectations without the parts cases"; exit 5; }
date '+%H:%M:%S A3 checks start'
"$TOOL" 0 entry 0 -- parser-suite "$R" "$GRAPH" "$EXP" "$A/light/ps-candidate" > ps-candidate.out 2>&1
echo "parser-suite candidate: exit $? | $(grep -a -E '^PARSER-SUITE' ps-candidate.out | tail -n 1)"
"$BTOOL" 0 entry 0 -- parser-suite "$R" "$BGRAPH" "$EXPB" "$A/light/ps-base" > ps-base.out 2>&1
echo "parser-suite base:      exit $? | $(grep -a -E '^PARSER-SUITE' ps-base.out | tail -n 1)"
"$TOOL" 0 entry 0 -- parser-bounds "$R" "$GRAPH" "$EXPB2" "$A/light/pb-candidate" > pb-candidate.out 2>&1
echo "parser-bounds candidate: exit $? | $(grep -a -E '^PARSER-BOUNDS' pb-candidate.out | tail -n 1)"
"$BTOOL" 0 entry 0 -- parser-bounds "$R" "$BGRAPH" "$EXPB2" "$A/light/pb-base" > pb-base.out 2>&1
echo "parser-bounds base:      exit $? | $(grep -a -E '^PARSER-BOUNDS' pb-base.out | tail -n 1)"
python -I "$T/p0_same.py" "$BGRAPH" "$GRAPH" "$CORPUS" "$EXPB" > p0-same.out 2>&1; rc=$?
echo "corpus by its cases: $(tail -n 1 p0-same.out) | different lines: $(grep -c '^DIFFERENT' p0-same.out) | python exit $rc"
grep -a -A 2 '^DIFFERENT' p0-same.out | head -n 12 | cut -c1-300
python -I "$T/a3_same_tree.py" "$BGRAPH" "$GRAPH" "$PREDICT" "$R/selfbuild/src" "$R/selfbuild/tools" "$R/selfbuild/tests" "$R/tests/parser" > tree-same.out 2>&1; rc=$?
echo "own sources and the parser corpus: $(tail -n 1 tree-same.out) | python exit $rc"
cut -c1-260 tree-same.out | grep -v '^A3-TREE' | head -n 60
python -I "$T/a3_same_tree.py" "$BGRAPH" "$GRAPH" "$PREDICT" "$R/docs" > tree-same-docs.out 2>&1; rc=$?
echo "docs sources: $(tail -n 1 tree-same-docs.out) | python exit $rc"
cut -c1-260 tree-same-docs.out | grep -v '^A3-TREE' | head -n 40
# The expected output was written with LF, the receipt with the line ends of the shell: the comparison folds CR (as the
# suite does for both sides of a print).
python -I "$B/p1-01/p0mix_py_pairs.py" "$GRAPH" "$A/pairs" > "$A/pairs.out" 2>&1; rc=$?
if [ $rc = 0 ] && diff --strip-trailing-cr -q "$B/p0mix-a3/pairs-expected.out" "$A/pairs.out" > pairs-diff.out 2>&1; then echo "paired control: EQUAL to the expected output with CR folded (26 pairs, 6 alone forms)"; else echo "paired control: DIFFERS from the expected output or did not end (python exit $rc)"; cut -c1-300 pairs-diff.out | head -n 20; fi
python -I "$T/a2_corpus.py" "$GRAPH" "$A/light/corpus-parts.tsv" "$CORPUS" > corpus-parts.out 2>&1; rc=$?
echo "corpus in parts: $(grep -a -E '^A2-CORPUS (lines|offsets|each)' corpus-parts.out | tr '\n' ';' | cut -c1-260) | python exit $rc"
python -I "$T/probe_pairs.py" "$BGRAPH" "$GRAPH" "$B/g1a-01/smoke/probes-a" "$B/g1a-01/smoke/probes-b" > probes.out 2>&1; rc=$?
echo "probes: $(tail -n 1 probes.out) | python exit $rc"; grep -a -A 1 '^DIFFERENT' probes.out | cut -c1-240
python -I "$T/bounds_diff.py" "$BGRAPH" "$GRAPH" "$CORPUS" "$EXPB2" > bounds-diff.out 2>&1; rc=$?
echo "ledgers: $(tail -n 1 bounds-diff.out) | python exit $rc"
python -I "$B/p1-01/p1_hosted_sweep.py" "$BS" "$BT" "$S" "$TAG" "$A/hosted" > hosted-sweep.out 2>&1; rc=$?
echo "$(tail -n 1 $A/light/hosted-sweep.out) | python exit $rc"
python -I "$T/a3_hosted_probe.py" "$BS" "$BT" "$S" "$TAG" "$A/hosted-probe" > "$A/hosted-probe.out" 2>&1; rc=$?
echo "hosted probe: $(grep -a -c '^== ' $A/hosted-probe.out) programs translated by both frontends | $(tail -n 1 $A/hosted-probe.out) | python exit $rc"
date '+%H:%M:%S A3 checks end'
echo "A3-CHECKS-DONE"
