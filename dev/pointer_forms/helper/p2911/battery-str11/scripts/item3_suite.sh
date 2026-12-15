#!/usr/bin/env bash
# battery-str11 item 3 -- parser-suite 556 on the str11 stage + p0_same str11 vs str10
# (helper, 5 Dec 2026).  Direct calls, no lock, no build.
set -u
S=/opt/apps/LMX/build2/opus-lw/stage-linux-str11
G11=$S/opus-linux-str11-graph02/graph_trans-prod.exe
G10=/opt/apps/LMX/build2/opus-lw/stage-linux-str10/opus-linux-str10-graph02/graph_trans-prod.exe
TOOL=$S/opus-linux-str11-tool01/lmxtool-tool.exe
REPO=/home/mtk/bat11/repo
OUT=/home/mtk/bat11/item3
mkdir -p "$OUT"
sha256sum "$G11" "$G10" "$TOOL" > "$OUT/binaries.sha256"
"$TOOL" 0 entry 0 -- parser-suite "$REPO" "$G11" \
  "$REPO/tests/parser/current/expectations.json" "$OUT/suite" \
  > "$OUT/suite-str11tool-str11graph.log" 2> "$OUT/suite-str11.err"
echo "suite exit $?"
tail -2 "$OUT/suite-str11tool-str11graph.log"
grep "^FAIL" "$OUT/suite-str11tool-str11graph.log" > "$OUT/failed-names.txt"
cat "$OUT/failed-names.txt"
python3 -I /home/mtk/bat11/scripts/p0_same.py "$G11" "$G10" \
  "$REPO/tests/parser/current" "$REPO/tests/parser/current/expectations.json" \
  > "$OUT/p0_same.log" 2>&1
echo "p0_same exit $?"
tail -2 "$OUT/p0_same.log"
