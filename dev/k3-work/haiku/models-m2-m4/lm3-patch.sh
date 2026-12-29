#!/bin/sh
# lm3-patch.sh (haiku, 27 Dec 2026; helper's request): a copy of the tree with tools/lm3 gets helper's patch apply_lm3_last_group.py
# (main 2f3f0e097); the second run of the patch must answer 2; then the LM3 product OUT2 is built with LM3_TREE=1 from that copy.
# Work in WSL /tmp only. Run through room_wsl_q.sh only; the product is then used by lm3-probe.sh.
D=/tmp/k3-haiku-lm3b
T=$D/tree
OUT2=$D/OUT2
rm -rf "$D"
mkdir -p "$D" || exit 2
cp -r /tmp/k3-haiku-lm3/tree "$T" || { echo "copy of the tree failed"; exit 2; }
PATCH=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/root-scripts/apply_lm3_last_group.py
rc1=0; python3 -B "$PATCH" "$T" || rc1=$?; echo "patch run 1 exit $rc1"
rc2=0; python3 -B "$PATCH" "$T" || rc2=$?; echo "patch run 2 exit $rc2 (must be 2)"
rc3=0; (cd "$T" && LM3_TREE=1 sh tools/lm3/build.sh /home/mtk/k3-tool/lmx "$OUT2") > "$D/build.log" 2>&1 || rc3=$?
echo "build exit $rc3 (log $D/build.log)"
[ -x "$OUT2" ] && echo "product: $OUT2" || { echo "no product"; tail -n 8 "$D/build.log"; }
echo "lm3-patch done"
