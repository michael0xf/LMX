#!/bin/sh
# lm3-main.sh (haiku, 27 Dec 2026; helper's request): the LM3 product built from main's tools/lm3 (archive of HEAD, tar in my scratch folder),
# with helper's patch apply_lm3_last_group.py (main, the record check). The first run of the patch must answer 0, the second 2; then the
# product OUT3 is built with LM3_TREE=1 from that copy. WSL /tmp only. Run through room_wsl_q.sh only.
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/uncalled
D=/tmp/k3-haiku-main
T=$D/tree
OUT3=$D/OUT3
rm -rf "$D"
mkdir -p "$T" || exit 2
tar -xf "$S/main-tree.tar" -C "$T" || { echo "extract of main failed"; exit 2; }
PATCH=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/root-scripts/apply_lm3_last_group.py
rc1=0; python3 -B "$PATCH" "$T" || rc1=$?; echo "patch run 1 exit $rc1"
rc2=0; python3 -B "$PATCH" "$T" || rc2=$?; echo "patch run 2 exit $rc2 (must be 2)"
rc3=0; (cd "$T" && LM3_TREE=1 sh tools/lm3/build.sh /home/mtk/k3-tool/lmx "$OUT3") > "$D/build.log" 2>&1 || rc3=$?
echo "build exit $rc3 (log $D/build.log)"
[ -x "$OUT3" ] && echo "product: $OUT3" || { echo "no product"; tail -n 8 "$D/build.log"; }
echo "lm3-main done"
