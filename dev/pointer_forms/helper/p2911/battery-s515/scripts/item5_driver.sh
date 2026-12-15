#!/usr/bin/env bash
# battery-s515 item 5 -- the driver.c compare class of the two phases on THIS stage
# (helper, 5 Dec 2026).  Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.
# Pure file compare -- no build, no lock.
set -u
S=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-15
A=$S/opus-linux-s5-15-rt01/driver.c
B=$S/opus-linux-s5-15-rt02/driver.c
OUT=/home/mtk/bats515/item5
mkdir -p "$OUT"
sha256sum "$A" "$B" | sed "s|$S/||" > "$OUT/driver.sha256"
{ stat -c "%s %n" "$A"; stat -c "%s %n" "$B"; } | sed "s|$S/||" > "$OUT/driver.bytes.txt"
if cmp -s "$A" "$B"; then
  echo "EQUAL" > "$OUT/driver.compare.txt"
else
  { echo "DIFFER"; echo "-- first differing bytes (cmp -l, octal offsets, first 100) --"; cmp -l "$A" "$B" 2>&1 | head -100; } > "$OUT/driver.compare.txt"
fi
cat "$OUT/driver.compare.txt"
cat "$OUT/driver.bytes.txt"
cat "$OUT/driver.sha256"
