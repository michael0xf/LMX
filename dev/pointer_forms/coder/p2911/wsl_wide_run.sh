#!/bin/bash
# coder, 4 December 2026. The wide set of a built s5 stage on WSL, run by coder: the four parts on the stage's own
# fixtures, then the counts.   bash wsl_wide_run.sh LABEL
# Run inside WSL; the chain log stays with the other chain logs of the clone. A label runs once -- except the
# placeholder that start_pf_s5.sh leaves when the wide set was skipped (LW_SKIP_PARTS): it is replaced by the run.
set -u
L=$1
case "$L" in ""|*[!A-Za-z0-9_-]*) echo "invalid label: $L"; exit 2 ;; esac
cd /opt/apps/LMX || exit 2
OUT=build2/opus-lw/chain-$L-parts.out
if [ -e "$OUT" ]; then
  if [ "$(cat "$OUT")" = "parts skipped (LW_SKIP_PARTS)" ]; then
    rm -f "$OUT"
  else
    echo "EXISTS: $OUT (already run or started)"; exit 3
  fi
fi
echo "start $(date +%H:%M:%S)"
bash dev/leaf_writer/opus/l1/run_lw_parts.sh "$L" > "$OUT" 2>&1
rc=$?
echo "run_lw_parts exit $rc at $(date +%H:%M:%S)"
grep -E "^$L-part[0-9] (start|rc) |chain done" "$OUT" | cut -c1-160
for p in 1 2 3 4; do
  echo "part $p: $(tail -n 1 build2/opus-lw/$L/graph-part$p/graph-rows/graph-rows-part$p.out 2>/dev/null | cut -c1-200)"
done
exit $rc
