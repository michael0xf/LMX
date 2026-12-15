#!/bin/bash
# coder: a chain of a K2 S2 candidate (C(args) by the norm): a fresh private stage from the accepted S1 stage with the
# changed tree files put in place, then k3n_chain.sh with the accepted S1 set as the producers.
#   bash k2s2_chain.sh ACC_DIR TAG STAGE_NAME [REL ...]      (accepted stage coder-k2s1c-build-01)
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
ACC=$CF/coder-k2s1c-build-01
A=$1; TAG=$2; SN=$3; shift 3
S=$CF/$SN
TREE=C:/Nyasha_Planet/LMX/selfbuild
python -I $TMP/d7_stage.py $ACC $S $TREE "$@" || exit 3
bash $TMP/k3n_chain.sh $A $TAG $S $ACC/coder-k2s1c-tool01/lmxtool-tool.exe $ACC/coder-k2s1c-feh01/l2trans.exe $ACC/coder-k2s1c-rt02
