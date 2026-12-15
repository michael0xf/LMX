#!/bin/bash
# coder: a chain of an S3 candidate (`call` keeps only [code] and [args, code]): a fresh private stage from a given
# accepted stage with the changed tree files put in place, then k3n_chain.sh with the set of that accepted stage as
# the producers. Every file changed against the accepted stage must be named in REL.
#   bash k3s_chain.sh BASE_STAGE BASE_TAG ACC_DIR TAG STAGE_NAME [REL ...]
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
BASE=$1; BTAG=$2; A=$3; TAG=$4; SN=$5; shift 5
S=$CF/$SN
TREE=C:/Nyasha_Planet/LMX/selfbuild
python -I $TMP/d7_stage.py $BASE $S $TREE "$@" || exit 3
bash $TMP/k3n_chain.sh $A $TAG $S $BASE/$BTAG-tool01/lmxtool-tool.exe $BASE/$BTAG-feh01/l2trans.exe $BASE/$BTAG-rt02
