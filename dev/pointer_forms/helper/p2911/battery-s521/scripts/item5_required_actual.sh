#!/usr/bin/env bash
# battery-s521 item 5 -- the 16 required_actual observations on the s5-21 stage (helper, 5 Dec 2026).
# Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.
# Direct interp runs, no lock, no build.  The unit and its pending expectations are copied from the
# worktree and pinned by the JSON's own sha256 before the runs.  The proposed runner is the direct
# graph run per observation with the Observed dump read after it (item5_check.py); the runner is NOT
# written into the stage and no stage file is touched.
set -u
S=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-21
G=$S/opus-linux-s5-21-graph02/graph_trans-prod.exe
WIN=/mnt/c/Nyasha_Planet/LMX/tests/required_actual
D=/home/mtk/bats521/item5
OUT=$D/runs
mkdir -p "$OUT"
rm -f "$D"/required_actual.lm2 "$D"/expectations.pending.json
cp -a "$WIN/required_actual.lm2" "$WIN/expectations.pending.json" "$D/"
sha256sum "$G" > "$OUT/graph.sha256"
{
  echo "unit copied from $WIN at $(date '+%Y-%m-%d %H:%M:%S %z')"
  sha256sum "$D/required_actual.lm2"
  python3 - "$D/expectations.pending.json" <<'EOF'
import io, json, sys
p = json.load(io.open(sys.argv[1], encoding="utf-8"))
print("pinned sha256:", p["sha256"])
EOF
  actual=$(sha256sum "$D/required_actual.lm2" | cut -d' ' -f1)
  pinned=$(python3 - "$D/expectations.pending.json" <<'EOF'
import io, json, sys
print(json.load(io.open(sys.argv[1], encoding="utf-8"))["sha256"])
EOF
)
  if [ "$actual" = "$pinned" ]; then echo "VERIFY: unit sha256 matches the pending JSON's pin"; else echo "VERIFY: MISMATCH"; fi
} > "$OUT/unit-verify.txt" 2>&1
cat "$OUT/unit-verify.txt"
python3 -I /home/mtk/bats521/scripts/item5_check.py "$G" "$D" "$OUT" > "$OUT/item5-runs.log" 2>&1
echo "item5 exit $?"
tail -2 "$OUT/item5-runs.log"
