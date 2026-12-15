#!/usr/bin/env bash
# battery-s515 item 1 -- parser-suite 556 on the s5-15 stage (helper, 5 Dec 2026).
# Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.
# Direct calls, no lock, no build.
set -u
S=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-15
G15=$S/opus-linux-s5-15-graph02/graph_trans-prod.exe
TOOL=$S/opus-linux-s5-15-tool01/lmxtool-tool.exe
REPO=/home/mtk/bats515/repo
OUT=/home/mtk/bats515/item1
mkdir -p "$OUT"
sha256sum "$G15" "$TOOL" > "$OUT/binaries.sha256"
"$TOOL" 0 entry 0 -- parser-suite "$REPO" "$G15" \
  "$REPO/tests/parser/current/expectations.json" "$OUT/suite" \
  > "$OUT/suite-s515tool-s515graph.log" 2> "$OUT/suite-s515.err"
echo "suite exit $?"
tail -2 "$OUT/suite-s515tool-s515graph.log"
grep "^FAIL" "$OUT/suite-s515tool-s515graph.log" > "$OUT/failed-names.txt"
cat "$OUT/failed-names.txt"
