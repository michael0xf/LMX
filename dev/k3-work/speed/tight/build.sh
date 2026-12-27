# the tree of 226 with lequal, then tight, through the generations
R=/mnt/c/Nyasha_Planet/LMX; S=/tmp/k3-speed-le-tree; T=/tmp/k3-speed-tg-tree
rm -rf "${T:?}" /tmp/k3-coder-fast-speed-tg; mkdir -p $T; cp -r $S/. $T/
python3 -I $R/dev/k3-work/speed/tight/apply.py $T/lmx-dev/kernel-3/kernel || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-tg $T /tmp/k3-coder-fast-speed-le/generations/b/3 data_rows callback >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-tg/log; i=0; sleep 20; while [ $i -lt 90 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done
grep -E "GENERATIONS|FAST-DONE|not written|^--- product|=== [0-9]|refus|not yet|not a" $L | cut -c1-200
