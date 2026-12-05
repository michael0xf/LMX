#!/usr/bin/env bash
# battery-s521 item 2 -- p0_same s5-21 vs s5-17 over the whole parser corpus (helper, 5 Dec 2026).
# Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.
# Direct calls, no lock, no build.
set -u
S21=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-21
S17=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-17
G21=$S21/opus-linux-s5-21-graph02/graph_trans-prod.exe
G17=$S17/opus-linux-s5-17-graph02/graph_trans-prod.exe
REPO=/home/mtk/bats521/repo
OUT=/home/mtk/bats521/item2
mkdir -p "$OUT"
sha256sum "$G21" "$G17" | sed "s|$S21/||; s|$S17/||" > "$OUT/binaries.sha256"
python3 -I /home/mtk/bats521/scripts/p0_same.py "$G21" "$G17" \
  "$REPO/tests/parser/current" "$REPO/tests/parser/current/expectations.json" \
  > "$OUT/p0_same.log" 2>&1
echo "p0_same exit $?"
tail -3 "$OUT/p0_same.log"
