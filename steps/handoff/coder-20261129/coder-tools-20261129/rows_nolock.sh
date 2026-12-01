#!/bin/bash
# coder: measurement runs (no pin: exit 0, one run, answer not pinned) of probes on one set WITHOUT the machine lock:
# for light runs while a wide run holds the lock (an interpreter run of a few seconds). ENTRY: the entry argument.
#   [ENTRY=Main] bash rows_nolock.sh STAGE TAG OUT SRCDIR NAME [NAME ...]
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
S=$1; TAG=$2; O=$3; D=$4; shift 4
for n in "$@"; do
    mkdir -p $O
    rm -rf $O/$n
    SRC=$D/$n.lm3
    [ -f $SRC ] || SRC=$D/$n.lm2
    ( cd $S && "$S/$TAG-tool01/lmxtool-tool.exe" 0 entry 0 -- graph-check $R $S $B $S/$TAG-feh01/l2trans.exe $S/$TAG-rt02 $S/$TAG-graph02/graph_trans-prod.exe $O/$n $SRC $D/$n.expected 0 1 0 $ENTRY > $O/$n.log 2>&1 )
    echo "[$TAG] $n: tool exit $? | $(grep -a 'GRAPH-CHECK' $O/$n.log | awk '{print $2, $4}' | tr '\n' ' ') | interp: $(grep -a -o 'graph: run answered [0-9]*' $O/$n/interp.log | head -n 1)"
    python C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/after_block.py $O/$n
done
