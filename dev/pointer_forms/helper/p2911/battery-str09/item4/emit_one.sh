#!/usr/bin/env bash
# battery-str09 item 4 -- the emitted C of the block fixtures on ONE stage
# (helper, 5 Dec 2026).  Light direct calls, no lock.
#   emit_one.sh STAGE_DIR FIXTURE_PATH OUT_DIR
# Runs the lmxtool graph-check (interp + native + forced in one call; the
# EXPECTED path is deliberately nonexistent -- records only from runs, as in
# battery-str07 item 7) and extracts the emitted value lines from p.lm1 and
# p.c of the native and forced routes plus the interp AFTER print.
set -u
STAGE=$1; FIXTURE=$2; OUT=$3
REPO=/opt/apps/LMX
TOOL=$(ls "$STAGE"/*tool01/lmxtool-tool.exe | head -1)
FE=$(ls "$STAGE"/*feh01/l2trans.exe | head -1)
RT=$(ls -d "$STAGE"/*rt02 | head -1)
GRAPH=$(ls "$STAGE"/*graph02/graph_trans-prod.exe | head -1)
BASE=$(ls -d $REPO/build2/seed-build/seed-linux-028106ae1162 | head -1)
NAME=$(basename "$FIXTURE")
mkdir -p "$OUT"
cd "$STAGE"
"$TOOL" 0 entry 0 -- graph-check "$REPO" "$STAGE" "$BASE" "$FE" "$RT" "$GRAPH" \
    "$OUT" "$FIXTURE" "$OUT/expected-missing.expected" 0 1 0 \
    > "$OUT/graph-check.out" 2> "$OUT/graph-check.err"
echo "graph-check exit $? for $NAME"
# the interp AFTER print (the graph value lines)
awk '/GRAPH-AFTER-BEGIN/,/GRAPH-AFTER-END/' "$OUT/interp.log" > "$OUT/interp.after.txt" 2>/dev/null
# the emitted value lines: every lmx_graph_word call with its byte text and length
for MODE in native forced; do
    if [ -f "$OUT/$MODE/p.lm1" ]; then
        grep -n 'lmx_graph_word' "$OUT/$MODE/p.lm1" > "$OUT/$MODE.value-lines.lm1.txt"
        grep -n 'lmx_graph_word' "$OUT/$MODE/p.c" > "$OUT/$MODE.value-lines.c.txt"
        wc -c "$OUT/$MODE/p.lm1" "$OUT/$MODE/p.c" > "$OUT/$MODE.sizes.txt"
    else
        echo "no p.lm1 on $MODE" > "$OUT/$MODE.value-lines.lm1.txt"
    fi
done
cp "$OUT/graph-check.err" "$OUT/graph-check.err.copy" 2>/dev/null
tail -5 "$OUT/native/emit.log" > "$OUT/native.emit.tail" 2>/dev/null
tail -5 "$OUT/native/run.log" > "$OUT/native.runlog.tail" 2>/dev/null
tail -5 "$OUT/forced/run.log" > "$OUT/forced.runlog.tail" 2>/dev/null
