#!/bin/bash
# coder, 5 December 2026. The fixed point of a self-build (decision K20): the second full build of the SAME tree with the
# frontend of the first build in role of FE0 -- no reference (with a reference to the same stage the plan is quick and
# copies the products): then the kernel self-tests and the byte comparison of the twelve products.
#   bash wsl_s5_g2.sh LABEL            (LABEL = the accepted full build; the second build is LABEL-g2)
# Run inside WSL after the seed was refreshed from LABEL (17.3 before 17.4: the base stage and its headers must be of
# the line's generation when the new frontend translates build-self).
set -u
L=$1
cd /opt/apps/LMX || exit 2
B=/opt/apps/LMX/build2/opus-lw
FE=$B/stage-$L/opus-$L-feh01/l2trans.exe
TREE=$B/tree-src-$L
[ -x "$FE" ] && [ -d "$TREE" ] || { echo "missing the frontend of $L or its tree"; exit 5; }
[ -e "$B/stage-$L-g2" ] && { echo "label $L-g2 already used"; exit 5; }
git pull --ff-only 2>&1 | tail -n 1
git log --oneline -1 | cut -c1-90
echo "g2 start $(date +%H:%M:%S) | FE0 $FE"
LW_FE0=$FE bash dev/leaf_writer/opus/l1/lw_build.sh "$L-g2" "$TREE" > "$B/$L-g2-build.out" 2>&1
rc=$?
echo "lw_build exit $rc at $(date +%H:%M:%S)"
grep -E "exit [0-9]+ \||^LW-|^rt02|^graph02|^feh01|^rt01|^plan:" "$B/$L-g2-build.out" | cut -c1-150
if [ "$rc" = 0 ]; then
  bash dev/leaf_writer/opus/l1/lw_selftests.sh "$L-g2" > "$B/$L-g2-selftests.out" 2>&1
  echo "selftests exit $?"
  tail -n 2 "$B/$L-g2-selftests.out" | cut -c1-150
  echo "=== the twelve products, $L against $L-g2"
  bash /mnt/c/Nyasha_Planet/LMX/dev/pointer_forms/coder/p2911/fixed_point_cmp.sh "$B/stage-$L" "$L" "$B/stage-$L-g2" "$L-g2"
  echo "fixed_point_cmp exit $?"
fi
exit $rc
