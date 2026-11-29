#!/bin/bash
# coder: translate one machine test module of the tree by hand with a set's frontend, as the suite does
# (--library --machine CHECK --header UNIT.h.lm1 UNIT.lm2 convert.lm2 primitive.lm2 UNIT.lm1), cwd = STAGE/src/l2src.
# The tree's test file is copied into the private stage as the unit module; nothing else in the stage is touched.
#   bash dyn_l2.sh STAGE TAG TREE_TEST_FILE CHECK
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
S=$1; TAG=$2; T=$3; C=$4
STEM=$(basename "$T" .lm2)
U=lmx_unit_${C}_${STEM}
cp "$T" $S/src/l2src/$U.lm2
( cd $S/src/l2src && ../../$TAG-feh01/l2trans.exe 0 entry 0 -- --library --machine $C --header $U.h.lm1 $U.lm2 convert.lm2 primitive.lm2 $U.lm1 > $CF/k2s3-01/dyn-l2.log 2>&1 )
echo "l2trans exit $? | $(grep -a -c 'l2trans error' $CF/k2s3-01/dyn-l2.log) error lines"
grep -a 'l2trans error\|l2trans detail' $CF/k2s3-01/dyn-l2.log | head -n 8 | cut -c1-240
