#!/usr/bin/env bash
# battery-s515 item 2 -- p0_same s5-15 vs str11 over the corpus (helper, 5 Dec 2026).
# Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.
# Direct calls, no lock, no build.
set -u
S=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-15
G15=$S/opus-linux-s5-15-graph02/graph_trans-prod.exe
G11=/opt/apps/LMX/build2/opus-lw/stage-linux-str11/opus-linux-str11-graph02/graph_trans-prod.exe
REPO=/home/mtk/bats515/repo
OUT=/home/mtk/bats515/item2
mkdir -p "$OUT"
sha256sum "$G15" "$G11" | sed "s|$S/||; s|/opt/apps/LMX/build2/opus-lw/||" > "$OUT/binaries.sha256"
python3 -I /home/mtk/bats515/scripts/p0_same.py "$G15" "$G11" \
  "$REPO/tests/parser/current" "$REPO/tests/parser/current/expectations.json" \
  > "$OUT/p0_same.log" 2>&1
echo "p0_same exit $?"
tail -3 "$OUT/p0_same.log"
