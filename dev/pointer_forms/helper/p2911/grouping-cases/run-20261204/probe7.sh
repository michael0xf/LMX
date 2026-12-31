#!/bin/bash
set -u
STAGE=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-09
TOOL=$STAGE/opus-linux-s5-09-tool01/lmxtool-tool.exe
FE=$STAGE/opus-linux-s5-09-feh01/l2trans.exe
RT=$STAGE/opus-linux-s5-09-rt02
GRAPH=$STAGE/opus-linux-s5-09-graph02/graph_trans-prod.exe
REPO=/opt/apps/LMX
W=/home/mtk/grouping-cases
rm -rf $W/check/t1
"$TOOL" 0 entry 0 -- graph-check "$REPO" "$STAGE" "$STAGE/opus-linux-s5-09-feh01" "$FE" "$RT" "$GRAPH" \
  "$W/check/t1" "$W/index_call.lm3" "$W/expected/index_call_refused.txt" 1 1 3 'Trial\run' 2>&1 | grep GRAPH-CHECK
echo "--- record:"
head -2 "$W/check/t1/record.txt"
