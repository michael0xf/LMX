#!/bin/bash
# coder: the three-way merge of the follow-up of the slice P0/MIX A2 over the tree as it is now (ours = the tree,
# base = the tree before A3, theirs = the reviewed dry copy), into the scratch directory p0mix-a2/followup/merge/:
# nothing of the tree is touched. The scanner module is not merged: the follow-up does not change it (the dry copy
# holds the predicate of A3 without its bound; the tree's text is the one that stays).
#   bash fu_merge.sh
R=C:/Nyasha_Planet/LMX
P=$R/build2/coder-grammar-20261127/p0mix-a2/followup
cd $R || exit 2
for f in src/l2src/p0_parser.lm2 src/l2src/l2_graph_tool.lm2 tools/build.lm2 tools/suite.lm2; do
    n=$(basename $f)
    cp selfbuild/$f $P/merge/$n.ours || { echo "FU-MERGE-REFUSED: the tree file $f"; exit 5; }
    git merge-file -p $P/merge/$n.ours $P/patch/base/$n $P/dry/selfbuild/$f > $P/merge/$n 2> $P/merge/$n.merge.log
    rc=$?
    echo "$n: merge-file exit $rc (the number of conflicts) | markers $(grep -c '^<<<<<<<' $P/merge/$n) | lines $(wc -l < $P/merge/$n)"
done
cmp selfbuild/src/l2src/p0_scan.lm2 $P/dry/selfbuild/src/l2src/p0_scan.lm2 > /dev/null 2>&1 && echo "p0_scan.lm2: the tree and the dry copy are equal" || { echo "p0_scan.lm2: the tree differs from the dry copy ($(diff selfbuild/src/l2src/p0_scan.lm2 $P/dry/selfbuild/src/l2src/p0_scan.lm2 | grep -c '^[<>]') lines): the tree's text stays"; }
