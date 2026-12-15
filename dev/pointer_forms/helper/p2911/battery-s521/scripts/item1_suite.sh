#!/usr/bin/env bash
# battery-s521 item 1 -- parser-suite 556 on the s5-21 stage (helper, 5 Dec 2026).
# Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.
# Direct calls, no lock, no build.
set -u
S=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-21
G=$S/opus-linux-s5-21-graph02/graph_trans-prod.exe
TOOL=$S/opus-linux-s5-21-tool01/lmxtool-tool.exe
REPO=/home/mtk/bats521/repo
OUT=/home/mtk/bats521/item1
mkdir -p "$OUT"
sha256sum "$G" "$TOOL" > "$OUT/binaries.sha256"
"$TOOL" 0 entry 0 -- parser-suite "$REPO" "$G" \
  "$REPO/tests/parser/current/expectations.json" "$OUT/suite" \
  > "$OUT/suite-s521tool-s521graph.log" 2> "$OUT/suite-s521.err"
echo "suite exit $?"
tail -4 "$OUT/suite-s521tool-s521graph.log"
# the case FAILs; the trailing driver FAIL line is kept apart
grep "^FAIL tests/" "$OUT/suite-s521tool-s521graph.log" > "$OUT/failed-names.txt"
grep -c "^FAIL tests/" "$OUT/suite-s521tool-s521graph.log"
cat "$OUT/failed-names.txt"
