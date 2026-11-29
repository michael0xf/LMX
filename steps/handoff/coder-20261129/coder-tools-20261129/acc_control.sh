#!/bin/bash
# coder: the control of the red rows on the ACCEPTED set (the set of the stage build2/sol-address-array-type-20261127:
# tool05, runtime12, Graph pointer02 and the frontend sol-k4-feh01) in a private copy of the accepted stage: the graph
# rows whose verdict changed in the candidate's run, then the rows of the full list named in a one-row list.
# Under the machine lock; nothing is removed.
#   bash acc_control.sh STAGE ACC_DIR GRAPH_LIST FULL_LIST
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
A=C:/Nyasha_Planet/LMX/build2/sol-address-array-type-20261127/stage
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
S=$1; OUT=$2; GLIST=$3; FLIST=$4
TOOL=$A/tool05/lmxtool-tool.exe
FE=$CF/sol-k4-build-17/sol-k4-feh01/l2trans.exe
RT=$A/runtime12
GRAPH=$A/pointer02/graph_trans-prod.exe
for p in "$TOOL" "$FE" "$RT/driver.o" "$GRAPH"; do [ -e "$p" ] || { echo "REFUSED: missing $p"; exit 5; }; done
mkdir -p $OUT
if mkdir "$T/machine.lock.d" 2>/dev/null; then echo "lock taken $(date '+%H:%M:%S')"; else echo "REFUSED: lock held"; exit 4; fi
echo "accepted: tool $(sha256sum $TOOL | cut -c1-8) frontend $(sha256sum $FE | cut -c1-8) runtime $(sha256sum $RT/driver.o | cut -c1-8) graph $(sha256sum $GRAPH | cut -c1-8)"
echo "graph rows of the accepted set: start $(date '+%H:%M:%S')"
python -I $TMP/rows_set.py "$GLIST" "$OUT/graph-rows" "$S" "$TOOL" "$FE" "$RT" "$GRAPH" "$S/tests/graph" > "$OUT/graph-rows.out" 2>&1
echo "graph rows: $(tail -n 1 "$OUT/graph-rows.out" | cut -c1-120) | verdicts $(ls "$OUT/graph-rows"/*.verdict 2>/dev/null | wc -l) | end $(date '+%H:%M:%S')"
cd "$S"
"$TOOL" 0 entry 0 -- suite "$FLIST" "$R" "$S" "$B" "$FE" "$RT/driver.o" "$OUT/full" "$RT/driver-observe.o" > "$OUT/full-suite.log" 2>&1
echo "full list rows on the accepted set: exit $? | $(grep -a -E '^SUITE ' "$OUT/full-suite.log" | tail -n 1 | cut -c1-120)"
grep -a -E '^(PASS|FAIL)' "$OUT/full-suite.log" | cut -c1-140
rmdir "$T/machine.lock.d"
echo "done $(date '+%H:%M:%S')"
