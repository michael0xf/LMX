#!/bin/bash
# coder: the whole check sequence of a built candidate set (labels TAG-tool01/feh01/rt02 of the stage) in one go,
# each step under the memory watchdog and the machine lock, nothing removed:
#   full list -> kernel self-tests -> graph fixture set (against BASE_GRAPH verdicts) -> bootstrap quick from the
#   candidate set as the base (two whole generations on a pure stage) -> the fixed-point comparison.
#   bash seq05.sh STAGE TAG ACC_DIR BASE_GRAPH_DIR PURE_STAGE SMOKE_LIST
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
S=$1; TAG=$2; A=$3; BASE=$4; PURE=$5; SMOKE=$6
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
FE=$S/$TAG-feh01/l2trans.exe
mkdir -p $A
date '+SP %H:%M:%S full list start'
bash "$T/gen_accept.sh" "$S" "$TAG" "$A" full; echo "FULL-RC $?"
date '+SP %H:%M:%S selftests start'
bash "$T/gen_accept.sh" "$S" "$TAG" "$A" selftests; echo "SELFTESTS-RC $?"
date '+SP %H:%M:%S graph set start'
bash "$T/graph_set.sh" "$S" "$TAG" "$A/graph" "$BASE" > $A/graph-set.out 2>&1; echo "GRAPH-SET-RC $?"
head -n 8 $A/graph-set.out | cut -c1-200
date '+SP %H:%M:%S bootstrap quick start'
bash "$T/g12_generations.sh" "$PURE" "$SMOKE" "$A/g12" "$TOOL" "$FE"; echo "GENERATIONS-RC $?"
bash "$T/g12_compare.sh" "$PURE" "$A/g12" "$PURE/selfhost/g2/tool/lmxtool-tool.exe" > $A/g12-compare.out 2>&1; echo "COMPARE-RC $?"
grep -a -E 'same|SAME|DIFFER|differ|difference' $A/g12-compare.out | cut -c1-200 | head -20
date '+SP %H:%M:%S sequence end'
