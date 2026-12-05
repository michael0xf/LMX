#!/usr/bin/env bash
# battery-str11 item 5 -- the nine entry_puts_triple_*, one graph-check per fixture,
# three routes (interp + native + forced in one call; the EXPECTED path deliberately
# nonexistent -- records only from runs).  helper, 5 Dec 2026.  Direct calls, no lock.
set -u
S=/opt/apps/LMX/build2/opus-lw/stage-linux-str11
TOOL=$(ls "$S"/*tool01/lmxtool-tool.exe | head -1)
FE=$(ls "$S"/*feh01/l2trans.exe | head -1)
RT=$(ls -d "$S"/*rt02 | head -1)
GRAPH=$(ls "$S"/*graph02/graph_trans-prod.exe | head -1)
BASE=/opt/apps/LMX/build2/seed-build/seed-linux-028106ae1162
REPO=/opt/apps/LMX
TESTS=/mnt/c/Nyasha_Planet/LMX/dev/l2src_sandbox/tests
OUT=/home/mtk/bat11/item5
mkdir -p "$OUT"
LIST="entry_puts_triple entry_puts_triple_lead entry_puts_triple_lead_sq entry_puts_triple_seven entry_puts_triple_seven_sq entry_puts_triple_single entry_puts_triple_runs entry_puts_triple_long entry_puts_triple_fence4"
for N in $LIST; do
  d=$OUT/logs/$N
  mkdir -p "$d"
  cd "$S"
  "$TOOL" 0 entry 0 -- graph-check "$REPO" "$S" "$BASE" "$FE" "$RT" "$GRAPH" \
    "$d" "$TESTS/$N.lm2" "$d/expected-missing.expected" 0 1 0 \
    > "$d/graph-check.out" 2> "$d/graph-check.err"
  echo "graph-check exit $? for $N"
  awk '/GRAPH-AFTER-BEGIN/,/GRAPH-AFTER-END/' "$d/interp.log" > "$d/interp.after.txt" 2>/dev/null
  for MODE in native forced; do
    if [ -f "$d/$MODE/p.lm1" ]; then
      grep -n lmx_graph_word "$d/$MODE/p.lm1" > "$d/$MODE.value-lines.lm1.txt"
      grep -n lmx_graph_word "$d/$MODE/p.c" > "$d/$MODE.value-lines.c.txt"
    else
      echo "no p.lm1 on $MODE" > "$d/$MODE.value-lines.lm1.txt"
    fi
  done
done
