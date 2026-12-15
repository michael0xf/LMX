#!/bin/bash
# coder: the patch of the dry copy of the slice P0/MIX A4 against the tree at HEAD, made from the files themselves and
# verified before it is installed: applied to a scratch copy of the two files of HEAD it must reproduce the dry copies
# byte for byte; on the tree of the repository only `git apply --check` runs. The numbers of the patch are printed by
# git (numstat) and counted from the file; the hand-over quotes them.
# Found on 29 Nov 02:41 SP: the patch written at 01:59:33 did not hold the two corrections saved in the dry copy at
# 02:00:23 (the closing `---` of the last block of `lm_graph_check_parts_file` and the guard before the release of the
# document of the whole reading). The stale file is kept beside the new one.
#   bash a4_patch_make.sh REPO
R=$1; B=$R/build2/coder-grammar-20261127; A=$B/p0mix-a4; S=$A/probe/patch-check/make
RELS="src/l2src/l2_graph_tool.lm2 tools/suite.lm2"
[ -e C:/Nyasha_Planet/LMX/build2/coder-grammar-20261127/p0mix-a4/probe/patch-check/make ] && { echo "A4-PATCH-REFUSED: $S exists; move it away first"; exit 5; }
mkdir -p $S/base/selfbuild/src/l2src $S/base/selfbuild/tools $S/tree/selfbuild/src/l2src $S/tree/selfbuild/tools
for rel in $RELS; do
    git -C $R show HEAD:selfbuild/$rel > $S/base/selfbuild/$rel || { echo "A4-PATCH-REFUSED: git show HEAD:selfbuild/$rel"; exit 5; }
    cp $S/base/selfbuild/$rel $S/tree/selfbuild/$rel
done
: > $S/a4-dry.patch
for rel in $RELS; do
    diff -u --label a/selfbuild/$rel --label b/selfbuild/$rel $S/base/selfbuild/$rel $A/dry/selfbuild/$rel >> $S/a4-dry.patch
    rc=$?
    [ $rc = 1 ] || { echo "A4-PATCH-REFUSED: diff exit $rc for $rel"; exit 5; }
done
( cd $S/tree && git apply $S/a4-dry.patch ); echo "apply on the scratch copy of the files of HEAD: exit $?"
for rel in $RELS; do
    cmp $S/tree/selfbuild/$rel $A/dry/selfbuild/$rel && echo "EQUAL to the dry copy, byte for byte: selfbuild/$rel"
done
for rel in $RELS; do
    cmp $S/base/selfbuild/$rel $B/p0mix-a4/patch/base/$(basename $rel) > /dev/null && echo "the base of HEAD equals patch/base: $rel"
done
( cd $R && git apply --check $S/a4-dry.patch ); echo "git apply --check on the tree of the repository: exit $?"
cd $R
echo "--- the numbers of the new patch (git numstat: added removed path):"
git apply --numstat $S/a4-dry.patch | tee $S/numstat.txt
echo "hunks: $(grep -c '^@@' $S/a4-dry.patch) | lines beginning with + without the file headers: $(grep '^+' $S/a4-dry.patch | grep -c -v '^+++') | lines beginning with - without the file headers: $(grep '^-' $S/a4-dry.patch | grep -c -v '^---')"
echo "--- the numbers of the stale patch of 01:59:"
git apply --numstat $A/patch/a4-dry.patch
echo "hunks: $(grep -c '^@@' $A/patch/a4-dry.patch) | added: $(grep '^+' $A/patch/a4-dry.patch | grep -c -v '^+++') | removed: $(grep '^-' $A/patch/a4-dry.patch | grep -c -v '^---')"
echo "--- the hashes:"
sha256sum $A/dry/selfbuild/src/l2src/l2_graph_tool.lm2 $A/dry/selfbuild/tools/suite.lm2 $S/a4-dry.patch | tee $S/sha256.txt
echo "--- the tree of the repository (must be empty below):"
git status --short | grep -v '^??'
echo "A4-PATCH-MADE"
