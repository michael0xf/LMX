#!/bin/bash
# coder: the light checks of the follow-up of the slice P0/MIX A2 (the resumable step of the prefix; the wait for a CR
# at its boundary; the deep look at a repeated continue) against its base set -- the published set of A3.
#   bash fu_checks.sh STAGE TAG ACC_DIR BASE_STAGE BASE_TAG BASE_COMMIT
#   1 parser-suite of the candidate with the expectations of the tree (the cases of the follow-up among them), and of
#     the base with the expectations before the follow-up (BASE_COMMIT)                                 2 parser-bounds, both
#   3 the corpus whole by its sources (the expectations before the follow-up), base against candidate
#   4 every source under the own roots and under docs, base against candidate: NO difference is allowed (the list of
#     the allowed shifts is empty)                                                         5 the paired control of A3 (its expected output)
#   6 the corpus of tests/parser in parts                                                   7 probes, ledgers, hosted sweep
# Every line ends by the exit of the producer that wrote it: a producer that did not end is not a passed check. A process
# that did not start (an NT status, no byte on a stream) is no verdict in any comparison: the scripts start it once more
# and stop at a second failure (NOT READ) -- two processes that did not start are never counted as one answer.
# The suite and bounds tools write into a NEW directory only: an existing one (exit 1, no line of the suite) is refused.
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
R=C:/Nyasha_Planet/LMX
B=$R/build2/coder-grammar-20261127
S=$1; TAG=$2; A=$3; BS=$4; BT=$5; BC=$6
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
GRAPH=$S/$TAG-graph02/graph_trans-prod.exe
BTOOL=$BS/$BT-tool01/lmxtool-tool.exe
BGRAPH=$BS/$BT-graph02/graph_trans-prod.exe
EXP=$R/tests/parser/current/expectations.json
EXPB=$A/expectations-before-the-followup.json
# The bounds are taken on the expectations that hold no case of the reading in parts (the file before the slice A2):
# parser-bounds asks the bounds of every case whose expected exit is 0, and the refused cases of `parts` would be
# counted as failed for both producers alike.
EXPB2=$A/expectations-without-parts.json
# No shift is allowed: the follow-up changes no reading of a whole source.
PREDICT=$A/no-shift-allowed.tsv
CORPUS=$R/tests/parser/current
PAIRS=$B/p0mix-a3/pairs-expected.out
for p in "$TOOL" "$GRAPH" "$BTOOL" "$BGRAPH" "$EXP" "$PAIRS"; do [ -e "$p" ] || { echo "FU-REFUSED: missing $p"; exit 5; }; done
[ -e "$A" ] || mkdir -p "$A"
mkdir -p $A/light
for d in ps-candidate ps-base pb-candidate pb-base; do
    [ -e "$A/light/$d" ] && { echo "FU-REFUSED: the receipts of an earlier run are in $A/light/$d; move them away first"; exit 5; }
done
cd $A/light
git -C $R show "$BC:tests/parser/current/expectations.json" > $EXPB || { echo "FU-REFUSED: the expectations before the follow-up ($BC)"; exit 5; }
git -C $R show 95fde1f01:tests/parser/current/expectations.json > $EXPB2 || { echo "FU-REFUSED: the expectations without the parts cases"; exit 5; }
: > $PREDICT
date '+%H:%M:%S FU checks start'
"$TOOL" 0 entry 0 -- parser-suite "$R" "$GRAPH" "$EXP" "$A/light/ps-candidate" > ps-candidate.out 2>&1
echo "parser-suite candidate: exit $? | $(grep -a -E '^PARSER-SUITE' ps-candidate.out | tail -n 1)"
"$BTOOL" 0 entry 0 -- parser-suite "$R" "$BGRAPH" "$EXPB" "$A/light/ps-base" > ps-base.out 2>&1
echo "parser-suite base:      exit $? | $(grep -a -E '^PARSER-SUITE' ps-base.out | tail -n 1)"
"$TOOL" 0 entry 0 -- parser-bounds "$R" "$GRAPH" "$EXPB2" "$A/light/pb-candidate" > pb-candidate.out 2>&1
echo "parser-bounds candidate: exit $? | $(grep -a -E '^PARSER-BOUNDS' pb-candidate.out | tail -n 1)"
"$BTOOL" 0 entry 0 -- parser-bounds "$R" "$BGRAPH" "$EXPB2" "$A/light/pb-base" > pb-base.out 2>&1
echo "parser-bounds base:      exit $? | $(grep -a -E '^PARSER-BOUNDS' pb-base.out | tail -n 1)"
python -I "$T/p0_same.py" "$BGRAPH" "$GRAPH" "$CORPUS" "$EXPB" > p0-same.out 2>&1; rc=$?
echo "corpus by its sources: $(tail -n 1 p0-same.out) | different lines: $(grep -c '^DIFFERENT' p0-same.out) | python exit $rc"
grep -a -A 2 '^DIFFERENT' p0-same.out | head -n 12 | cut -c1-300
python -I "$T/a3_same_tree.py" "$BGRAPH" "$GRAPH" "$PREDICT" "$R/selfbuild/src" "$R/selfbuild/tools" "$R/selfbuild/tests" "$R/tests/parser" > tree-same.out 2>&1; rc=$?
echo "own sources and the parser corpus: $(tail -n 1 tree-same.out) | python exit $rc"
cut -c1-260 tree-same.out | grep -v '^A3-TREE' | head -n 60
python -I "$T/a3_same_tree.py" "$BGRAPH" "$GRAPH" "$PREDICT" "$R/docs" > tree-same-docs.out 2>&1; rc=$?
echo "docs sources: $(tail -n 1 tree-same-docs.out) | python exit $rc"
cut -c1-260 tree-same-docs.out | grep -v '^A3-TREE' | head -n 40
# The expected output was written with LF, the receipt with the line ends of the shell: the comparison folds CR.
python -I "$B/p1-01/p0mix_py_pairs.py" "$GRAPH" "$A/pairs" > "$A/pairs.out" 2>&1; rc=$?
if [ $rc = 0 ] && diff --strip-trailing-cr -q "$PAIRS" "$A/pairs.out" > pairs-diff.out 2>&1; then echo "paired control: EQUAL to the expected output of A3 with CR folded (26 pairs, 6 alone forms)"; else echo "paired control: DIFFERS from the expected output of A3 or did not end (python exit $rc)"; cut -c1-300 pairs-diff.out | head -n 20; fi
python -I "$T/a2_corpus.py" "$GRAPH" "$A/light/corpus-parts.tsv" "$CORPUS" > corpus-parts.out 2>&1; rc=$?
echo "corpus in parts: $(grep -a -E '^A2-CORPUS (lines|offsets|each)' corpus-parts.out | tr '\n' ';' | cut -c1-260) | python exit $rc"
python -I "$T/probe_pairs.py" "$BGRAPH" "$GRAPH" "$B/g1a-01/smoke/probes-a" "$B/g1a-01/smoke/probes-b" > probes.out 2>&1; rc=$?
echo "probes: $(tail -n 1 probes.out) | python exit $rc"; grep -a -A 1 '^DIFFERENT' probes.out | cut -c1-240
python -I "$T/bounds_diff.py" "$BGRAPH" "$GRAPH" "$CORPUS" "$EXPB2" > bounds-diff.out 2>&1; rc=$?
echo "ledgers: $(tail -n 1 bounds-diff.out) | python exit $rc"
python -I "$B/p1-01/p1_hosted_sweep.py" "$BS" "$BT" "$S" "$TAG" "$A/hosted" > hosted-sweep.out 2>&1; rc=$?
echo "$(tail -n 1 $A/light/hosted-sweep.out) | python exit $rc"
date '+%H:%M:%S FU checks end'
echo "FU-CHECKS-DONE"
