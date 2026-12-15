#!/usr/bin/env bash
# battery-s521 item 3 -- the ten package-changed graph tests on the s5-21 stage, the wide-row route
# (helper, 5 Dec 2026).  Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.
# Direct calls, no lock, no build.  The runner is the wide set's own rows_set.py; the rows and pins are
# the a4-wide ones (graph-full-1..4.tsv, the pins of the expectations as published).
set -u
S=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-21
TOOL=$S/opus-linux-s5-21-tool01/lmxtool-tool.exe
FE=$S/opus-linux-s5-21-feh01/l2trans.exe
RT=$S/opus-linux-s5-21-rt02
GRAPH=$S/opus-linux-s5-21-graph02/graph_trans-prod.exe
FIX=$S/tests/graph
ROWS=/opt/apps/LMX/steps/handoff/coder-20261129/coder-tools-20261129/rows_set.py
OUT=/home/mtk/bats521/item3
mkdir -p "$OUT/rows"
sha256sum "$TOOL" "$FE" "$GRAPH" > "$OUT/binaries.sha256"
LIST=$OUT/required-rows.tsv
{
  printf 'name\tkind\tsource\tpin\tentry\n'
  printf 'bind_place_required_autofilled\tgraph\ttests/graph/bind_place_required_autofilled.lm3\t0 1 0\t\n'
  printf 'bind_place_required_computed\tgraph\ttests/graph/bind_place_required_computed.lm3\t0 1 0\t\n'
  printf 'bind_place_required_connected\tgraph\ttests/graph/bind_place_required_connected.lm3\t0 1 0\t\n'
  printf 'bind_place_required_uninit\tgraph\ttests/graph/bind_place_required_uninit.lm3\t1 1 5\t\n'
  printf 'bind_place_required_absent\tgraph\ttests/graph/bind_place_required_absent.lm3\t1 1 3\t\n'
  printf 'bind_place_required_inline\tgraph\ttests/graph/bind_place_required_inline.lm3\t1 1 5\t\n'
  printf 'marks_required_code\tgraph\ttests/graph/marks_required_code.lm3\t0 1 0\t\n'
  printf 'marks_required_data\tgraph\ttests/graph/marks_required_data.lm3\t0 1 0\t\n'
  printf 'marks_required_supplied\tgraph\ttests/graph/marks_required_supplied.lm3\t0 1 0\t\n'
  printf 'select_required_default\tgraph\ttests/graph/select_required_default.lm3\t0 1 0\t\n'
} > "$LIST"
python3 -I "$ROWS" "$LIST" "$OUT/rows" "$S" "$TOOL" "$FE" "$RT" "$GRAPH" "$FIX" > "$OUT/item3-runs.log" 2>&1
echo "rows_set exit $?"
tail -14 "$OUT/item3-runs.log"
for v in "$OUT"/rows/*.verdict; do
  echo "== $(basename "$v")"
  cat "$v"
done
grep -h "^GRAPH-CHECK" "$OUT"/rows/*.log | sort | uniq -c | sort -rn | head -30
