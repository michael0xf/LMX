#!/bin/bash
# bash start_pf_s5.sh LABEL  (L1.3 folders + dev/pointer_forms/*/src,tools + dev/pointer_forms/*/s5 at HEAD)
# Opus, 2 Dec 2026 (moved here from the session scratchpad for the handoff, from_opus.md).
# Overlay the executors' COMMITTED files (git archive HEAD, never a file in the middle of an edit) into tree-LABEL
# (stop on any overlay or dedent failure), build LABEL with the frontend FE0_OVERRIDE (default lw13a's), then
# self-tests and the four parts of the set. Waits while machine.lock.d is held.
L=$1
R=C:/Nyasha_Planet/LMX
D=$R/dev/leaf_writer/opus/l1
O=$R/build2/opus-lw
X=$O/head-$L
LOCK=$R/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d
until [ ! -e "$LOCK" ]; do sleep 20; done
cd $R || exit 2
[ -e $D/tree-$L ] && { echo "tree-$L exists" > $O/$L-overlay.out; exit 4; }
mkdir -p $X || exit 4
echo "HEAD $(git rev-parse --short HEAD)" > $O/$L-overlay.out
PF=""; for e in sonnet helper haiku; do for d in src tools; do git cat-file -e HEAD:dev/pointer_forms/$e/$d 2>/dev/null && PF="$PF dev/pointer_forms/$e/$d"; done; done
echo "PF:$PF" >> $O/$L-overlay.out
git archive HEAD dev/leaf_writer/sonnet/l1_3 dev/leaf_writer/helper/l1_3 dev/leaf_writer/haiku/l1_3 $PF | tar -x -C $X \
  || { echo "ARCHIVE FAILED" >> $O/$L-overlay.out; exit 4; }
Y=${X}-s5; mkdir -p $Y || exit 4
S5=""; for e in sonnet helper haiku; do git cat-file -e HEAD:dev/pointer_forms/$e/s5 2>/dev/null && S5="$S5 dev/pointer_forms/$e/s5"; done
echo "S5:$S5" >> $O/$L-overlay.out
[ -n "$S5" ] && { git archive HEAD $S5 | tar -x -C $Y || { echo "S5 ARCHIVE FAILED" >> $O/$L-overlay.out; exit 4; }; }
python -I $D/overlay_tree.py $R $D/tree1c $D/tree-$L $X/dev/leaf_writer/sonnet/l1_3 $X/dev/leaf_writer/helper/l1_3 \
  $X/dev/leaf_writer/haiku/l1_3 $(for e in sonnet helper haiku; do [ -d $X/dev/pointer_forms/$e ] && echo $X/dev/pointer_forms/$e; done) $(for e in sonnet helper haiku; do [ -d $Y/dev/pointer_forms/$e/s5 ] && echo $Y/dev/pointer_forms/$e/s5; done) >> $O/$L-overlay.out 2>&1 || { echo "OVERLAY FAILED" >> $O/$L-overlay.out; exit 4; }
python -I $D/check_dedent.py $(find $D/tree-$L -name "*.lm2") >> $O/$L-overlay.out 2>&1 \
  || { echo "DEDENT FAILED" >> $O/$L-overlay.out; exit 4; }
for f in src/l2src/lmx_graph.lm2 src/l2src/lmx_graph_run.lm2 src/l2src/lmx_walk_values.lm2 src/l2src/l2_graph_tool.lm2; do
  echo "$f $(sha256sum $D/tree-$L/$f | cut -c1-16)" >> $O/$L-overlay.out
done
echo "OVERLAY OK" >> $O/$L-overlay.out
export LW_FE0=${FE0_OVERRIDE:-$R/build2/opus-lw/stage-lw13a/opus-lw13a-feh01/l2trans.exe}
echo "FE0 $LW_FE0" >> $O/$L-overlay.out
bash $D/lw_build.sh $L $D/tree-$L > $O/$L-build.out 2>&1 || exit 3
bash $D/lw_selftests.sh $L > $O/$L-selftests.out 2>&1
bash $D/run_lw_parts.sh $L > $O/chain-$L-parts.out 2>&1
