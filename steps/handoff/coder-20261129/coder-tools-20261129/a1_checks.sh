#!/bin/bash
# coder: the checks of the slice P0/MIX A1 by the condition of Sol (the file and buffer inputs, the trees, the
# diagnostics and the boundary registers equal those of the base): the light checks of a parser change against the
# base set (g1a_light.sh) and the hosted frontend of the candidate against the base's on the sources with a string
# literal. Light producers only: no machine lock.
#   bash a1_checks.sh STAGE TAG ACC_DIR BASE_STAGE BASE_TAG
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
B=C:/Nyasha_Planet/LMX/build2/coder-grammar-20261127
S=$1; TAG=$2; A=$3; BS=$4; BT=$5
mkdir -p $A
date '+%H:%M:%S A1 checks start'
bash "$T/g1a_light.sh" "$S" "$TAG" "$A" "$BS" "$BT" > $A/light.out 2>&1
cut -c1-240 $A/light.out
python -I "$B/p1-01/p1_hosted_sweep.py" "$BS" "$BT" "$S" "$TAG" "$A/hosted" > $A/hosted-sweep.out 2>&1
tail -n 3 $A/hosted-sweep.out | cut -c1-240
date '+%H:%M:%S A1 checks end'
echo "A1-CHECKS-DONE"
