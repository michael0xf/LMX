#!/bin/bash
# helper, 5 Dec 2026. battery-s523: the runner rows of tests/required_actual on linux-s5-23.
# Read-only on the stage; the logs and the AFTER sections live in build2/coder-probes/battery-s523
# (WSL side); the receipts (summary.tsv) in dev/pointer_forms/helper/p2911/battery-s523/.
# Per row: the interpreter launch of the wrapper entry; the kernel answer; the AFTER values
# (Observed\entered, the Seen place) compared to the pending expectation; the AFTER section
# compared to the rule-written rows/<id>.expected.
L=${1:-linux-s5-23}
ROOT=/opt/apps/LMX
G=$ROOT/build2/opus-lw/stage-$L/opus-$L-graph02/graph_trans-prod.exe
ROWS=/mnt/c/Nyasha_Planet/LMX/tests/required_actual/rows
OUT=/mnt/c/Nyasha_Planet/LMX/build2/coder-probes/battery-s523
mkdir -p "$OUT"
cd "$ROWS" || exit 2
: > "$OUT/summary.tsv"
while IFS=$'\t' read -r name kind source pin entry; do
  log="$OUT/$name.log"
  rm -f "$log" "$OUT/$name.after"
  "$G" 0 entry 0 -- run "$name.lm2" 1 "$entry" > "$log" 2>&1
  rc=$?
  ans=$(grep -E 'graph: (run|build) answered' "$log" | head -n 1 | sed 's/.*answered //')
  [ -z "$ans" ] && ans=0
  ent=$(awk '/^GRAPH-AFTER-BEGIN/{a=1} a && /int: entered/{print $3; exit}' "$log" | tr -d '\r')
  val=$(awk '/^GRAPH-AFTER-BEGIN/{a=1} a && /^Seen:/{p=1} p && /int: value/{print $3; exit}' "$log" | tr -d '\r')
  ptr=$(awk '/^GRAPH-AFTER-BEGIN/{a=1} a && /^SeenPtr:/{p=1} p && /@: pointer/{print $3; exit}' "$log" | tr -d '\r')
  awk '/^GRAPH-AFTER-BEGIN/{a=1; next} /^GRAPH-AFTER-END/{a=0} a' "$log" > "$OUT/$name.after"
  exp_ok=FORM_DIFF
  if [ -f "$name.expected" ]; then
    if diff -q "$OUT/$name.after" "$name.expected" > /dev/null 2>&1; then exp_ok=FORM_OK; fi
  fi
  echo -e "$name\t$pin\tanswer=$ans\tentered=$ent\tvalue=${val:-$ptr}\t$exp_ok\trc=$rc" >> "$OUT/summary.tsv"
done < rows.tsv
cat "$OUT/summary.tsv"
cp "$OUT/summary.tsv" /mnt/c/Nyasha_Planet/LMX/dev/pointer_forms/helper/p2911/battery-s523/summary.tsv
