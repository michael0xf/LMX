#!/usr/bin/env bash
# battery-s515 item 4 -- the D-108 probes on the interp route (helper, 5 Dec 2026).
# Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.
# Direct calls, no lock, no build.  GRAPH 0 entry 0 -- run SRC 1
set -u
S=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-15
GRAPH=$S/opus-linux-s5-15-graph02/graph_trans-prod.exe
CASES=/mnt/c/Nyasha_Planet/LMX/dev/pointer_forms/helper/p2911/strings2-cases
OUT=/home/mtk/bats515/item4
mkdir -p "$OUT"
sha256sum "$GRAPH" > "$OUT/graph.sha256"
for N in str2_zero_byte str2_zero_byte_length; do
  d=$OUT/$N
  mkdir -p "$d"
  "$GRAPH" 0 entry 0 -- run "$CASES/$N.lmx" 1 > "$d/interp.log" 2> "$d/interp.err"
  echo "$N interp exit $?"
  sha256sum "$CASES/$N.lmx" > "$d/inputs.sha256"
  awk '/GRAPH-AFTER-BEGIN/,/GRAPH-AFTER-END/' "$d/interp.log" > "$d/after.txt"
  python3 -I /home/mtk/bats515/scripts/hexdump_lines.py "$d/after.txt" > "$d/after.hex.txt" 2>&1
done
