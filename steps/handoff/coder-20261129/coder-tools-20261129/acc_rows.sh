#!/bin/bash
# coder: the control of graph rows on the ACCEPTED set, one row per launch under a timeout (the accepted Graph did not
# return on one row on 2026-11-27): every row of LIST is run through lmxtool graph-check of the accepted tool, frontend,
# runtime and Graph producer in a private copy of the accepted stage; a row whose launch exceeds the limit is recorded
# as HANG. Under the machine lock; nothing is removed.
#   bash acc_rows.sh LIST OUT_DIR STAGE TIMEOUT_SECONDS
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
A=C:/Nyasha_Planet/LMX/build2/sol-address-array-type-20261127/stage
LIST=$1; OUT=$2; STAGE=$3; LIMIT=$4
TOOL=$A/tool05/lmxtool-tool.exe
FE=$CF/sol-k4-build-17/sol-k4-feh01/l2trans.exe
RT=$A/runtime12
GRAPH=$A/pointer02/graph_trans-prod.exe
for p in "$TOOL" "$FE" "$RT/driver.o" "$GRAPH" "$LIST"; do [ -e "$p" ] || { echo "REFUSED: missing $p"; exit 5; }; done
mkdir -p "$OUT/graph-rows" "$OUT/one"
if mkdir "$T/machine.lock.d" 2>/dev/null; then echo "lock taken $(date '+%H:%M:%S')"; else echo "REFUSED: lock held"; exit 4; fi
echo "accepted: tool $(sha256sum $TOOL | cut -c1-8) frontend $(sha256sum $FE | cut -c1-8) runtime $(sha256sum $RT/driver.o | cut -c1-8) graph $(sha256sum $GRAPH | cut -c1-8)"
tail -n +2 "$LIST" | cut -f1 | while IFS= read -r name; do
    [ -z "$name" ] && continue
    awk -F'\t' -v n="$name" '$1 == n' "$LIST" > "$OUT/one/$name.tsv"
    ( echo "name	kind	source	pin	entry"; cat "$OUT/one/$name.tsv" ) > "$OUT/one/$name.list.tsv"
    timeout "$LIMIT" python -I $TMP/rows_set.py "$OUT/one/$name.list.tsv" "$OUT/graph-rows" "$STAGE" "$TOOL" "$FE" "$RT" "$GRAPH" "$STAGE/tests/graph" > "$OUT/one/$name.out" 2>&1
    rc=$?
    if [ $rc -eq 124 ] || [ ! -e "$OUT/graph-rows/$name.verdict" ]; then
        echo "HANG $name" >> "$OUT/hangs.txt"
        echo "hang  $name"
    fi
done
rmdir "$T/machine.lock.d"
echo "verdicts $(ls "$OUT/graph-rows"/*.verdict 2>/dev/null | wc -l) | hangs $(cat "$OUT/hangs.txt" 2>/dev/null | wc -l) | done $(date '+%H:%M:%S')"
