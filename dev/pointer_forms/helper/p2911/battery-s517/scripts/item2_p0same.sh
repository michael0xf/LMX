#!/usr/bin/env bash
# battery-s517 item 2 -- p0_same s5-17 vs s5-16 over the corpus (helper, 5 Dec 2026).
# Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.
# Direct calls, no lock, no build.
set -u
S=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-17
G17=$S/opus-linux-s5-17-graph02/graph_trans-prod.exe
G16=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-16/opus-linux-s5-16-graph02/graph_trans-prod.exe
REPO=/home/mtk/bats517/repo
OUT=/home/mtk/bats517/item2
mkdir -p "$OUT"
sha256sum "$G17" "$G16" | sed "s|$S/||; s|/opt/apps/LMX/build2/opus-lw/||" > "$OUT/binaries.sha256"
python3 -I /home/mtk/bats517/scripts/p0_same.py "$G17" "$G16" \
  "$REPO/tests/parser/current" "$REPO/tests/parser/current/expectations.json" \
  > "$OUT/p0_same.log" 2>&1
echo "p0_same exit $?"
tail -3 "$OUT/p0_same.log"
