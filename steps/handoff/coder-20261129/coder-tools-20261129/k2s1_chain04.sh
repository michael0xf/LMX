#!/bin/bash
# coder: the second chain of K2 S1 (2026-11-25 16:10): the pass in its second form, two kernel names exported for the
# self-test dyn/graph_input_pass.lm2, the row registered, the manifest input list completed with 45 fixture files.
# A fresh private stage from the accepted one, every changed tree file put in place (also the fixtures the completed
# inputs.list names, so that the chain's verify stage covers them), then k3n_chain.sh in the background.
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
A=$CF/k2s1-01/chain04
S=$CF/coder-k2s1c-build-01
TREE=C:/Nyasha_Planet/LMX/selfbuild
# the fixture lines the completed inputs.list holds after its 1788th line, except the self-test itself
FIX=$(sed -n '1789,1834p' $TREE/inputs.list | grep -v "tests/dyn/")
N=$(echo "$FIX" | wc -l)
echo "fixture files to put in the stage: $N"
python -I $TMP/d7_stage.py $CF/coder-d5f-build-01 $S $TREE src/l2src/lmx_graph_run.lm2 tools/build.lm2 tests/dyn/graph_input_pass.lm2 tests/full-suite.tsv inputs.list $FIX || exit 3
bash $TMP/k3n_chain.sh $A coder-k2s1c $S $CF/coder-d5f-build-01/coder-d5f-tool01/lmxtool-tool.exe $CF/coder-d5f-build-01/coder-d5f-feh01/l2trans.exe $CF/coder-d5f-build-01/coder-d5f-rt02
