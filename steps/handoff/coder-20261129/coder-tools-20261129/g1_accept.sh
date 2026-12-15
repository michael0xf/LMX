#!/bin/bash
# coder: the receipts of a candidate of the grammar slices: parser-suite, parser-bounds, and the boundary listing and
# the check over the probes of the slice. Light runs only (no build, no lock).
#   bash g1_accept.sh ACC_DIR STAGE TAG LABEL
R=C:/Nyasha_Planet/LMX
A=$1; S=$2; TAG=$3; L=$4
T1=$S/$TAG-tool01/lmxtool-tool.exe
G=$S/$TAG-graph02/graph_trans-prod.exe
mkdir -p $A
echo "tool $(sha256sum $T1 | cut -c1-8) graph $(sha256sum $G | cut -c1-8)"
cd $S
# every label is new: the suite refuses an existing OUT, and nothing of an old run is removed
"$T1" 0 entry 0 -- parser-suite $R "$G" $R/tests/parser/current/expectations.json $A/$L-parser > $A/$L-parser.log 2>&1
echo "parser-suite exit $? | $(grep PARSER-SUITE $A/$L-parser.log)"
"$T1" 0 entry 0 -- parser-bounds $R "$G" $R/tests/parser/current/expectations.json $A/$L-bounds > $A/$L-parser-bounds.log 2>&1
echo "parser-bounds exit $? | $(grep PARSER-BOUNDS $A/$L-parser-bounds.log)"
P=$R/build2/coder-grammar-20261127/baseline-01/probes
O=$A/$L-probes
mkdir -p $O
for f in $P/*.lmx; do
  n=$(basename $f .lmx)
  "$G" 0 entry 0 -- p0 "$f" boundaries > $O/$n.boundaries 2> $O/$n.boundaries.err
  "$G" 0 entry 0 -- p0 "$f" bounds > $O/$n.bounds 2> $O/$n.bounds.err
done
echo "probes: $(ls $O/*.bounds | wc -l) files; FAIL lines: $(cat $O/*.bounds | grep -c '^FAIL')"
grep -h "^FAIL" $O/*.bounds | sort | uniq -c | sort -rn | head -20
