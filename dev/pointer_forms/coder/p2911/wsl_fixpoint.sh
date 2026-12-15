#!/bin/bash
# coder, 5 December 2026. A fixed-point pair of the self-build: a full build of the tree of TREE_LABEL with the frontend
# of FE_LABEL in the role of FE0 (no reference), its kernel self-tests, and the byte comparison of the twelve products
# of stage-FE_LABEL against the new stage. Waits for a free machine lock first (bounded).
#   bash wsl_fixpoint.sh TREE_LABEL FE_LABEL NEW_LABEL [WAIT_MINUTES=180]
# The pair (FE_LABEL, NEW_LABEL) is both translated by the line's own frontend when FE_LABEL itself was built with a
# frontend of the line: linux-s5-14-g2 (FE0 = the frontend of linux-s5-14) against linux-s5-14-g3 (FE0 = the frontend
# of g2). The first pair after a seed refresh (linux-s5-14 against g2) compares two translator generations.
set -u
T=$1
E=$2
N=$3
LIMIT=${4:-180}
cd /opt/apps/LMX || exit 2
B=/opt/apps/LMX/build2/opus-lw
LOCK=/opt/apps/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d
FE=$B/stage-$E/opus-$E-feh01/l2trans.exe
TREE=$B/tree-src-$T
[ -x "$FE" ] && [ -d "$TREE" ] || { echo "missing the frontend of $E or the tree of $T"; exit 5; }
[ -e "$B/stage-$N" ] && { echo "label $N already used"; exit 5; }
n=0
while [ -e "$LOCK" ]; do
  n=$((n + 1))
  if [ "$n" -ge "$LIMIT" ]; then
    echo "TIMEOUT: the machine lock was not free in $LIMIT minutes"; exit 4
  fi
  sleep 60
done
echo "start $(date +%H:%M:%S) | tree $T | FE0 $FE"
LW_FE0=$FE bash dev/leaf_writer/opus/l1/lw_build.sh "$N" "$TREE" > "$B/$N-build.out" 2>&1
rc=$?
echo "lw_build exit $rc at $(date +%H:%M:%S)"
grep -E "exit [0-9]+ \||^LW-|^rt02|^graph02|^feh01|^rt01" "$B/$N-build.out" | cut -c1-150
if [ "$rc" = 0 ]; then
  bash dev/leaf_writer/opus/l1/lw_selftests.sh "$N" > "$B/$N-selftests.out" 2>&1
  echo "selftests exit $?"
  tail -n 1 "$B/$N-selftests.out" | cut -c1-150
  echo "=== the twelve products, $E against $N"
  bash /mnt/c/Nyasha_Planet/LMX/dev/pointer_forms/coder/p2911/fixed_point_cmp.sh "$B/stage-$E" "$E" "$B/stage-$N" "$N"
  echo "fixed_point_cmp exit $?"
fi
exit $rc
