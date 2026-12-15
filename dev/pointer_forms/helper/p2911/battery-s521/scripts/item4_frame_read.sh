#!/usr/bin/env bash
# battery-s521 item 4 -- the frame_read control set on the s5-21 stage (helper, 5 Dec 2026).
# Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.
# Direct interp runs, no slot, no lock, no build.  The set is copied from the worktree and
# byte-verified (EXPECTED.tsv and the 107 program sources) before the runs.
set -u
S=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-21
G=$S/opus-linux-s5-21-graph02/graph_trans-prod.exe
WIN=/mnt/c/Nyasha_Planet/LMX/dev/leaf_writer/sonnet/controls/frame_read
SET=/home/mtk/bats521/item4/set
OUT=/home/mtk/bats521/item4
mkdir -p "$OUT"
rm -rf "$SET"
cp -a "$WIN" "$SET"
sha256sum "$G" > "$OUT/graph.sha256"
{
  echo "set copied from $WIN at $(date '+%Y-%m-%d %H:%M:%S %z')"
  echo "EXPECTED.tsv:"; sha256sum "$SET/EXPECTED.tsv"
  echo "programs: $(ls "$SET/programs" | wc -l) files"
  (cd "$SET" && find . -type f -print0 | sort -z | xargs -0 sha256sum) > /home/mtk/bats521/item4/set-copy.sha256
  (cd "$WIN" && find . -type f -print0 | sort -z | xargs -0 sha256sum) > /home/mtk/bats521/item4/set-win.sha256
  if cmp -s /home/mtk/bats521/item4/set-copy.sha256 /home/mtk/bats521/item4/set-win.sha256; then
    echo "VERIFY: byte-identical copy"
  else
    echo "VERIFY: DIFFER"
    diff /home/mtk/bats521/item4/set-copy.sha256 /home/mtk/bats521/item4/set-win.sha256 | head
  fi
} > "$OUT/set-verify.txt" 2>&1
cat "$OUT/set-verify.txt"
python3 -I /home/mtk/bats521/scripts/item4_check.py "$G" "$SET" "$OUT" > "$OUT/item4-runs.log" 2>&1
echo "item4 exit $?"
tail -2 "$OUT/item4-runs.log"
