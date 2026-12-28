# the tree of the 228 candidate with apply.py (MODE empty or `check`) through the generations; build.sh NAME [check]
R=/mnt/c/Nyasha_Planet/LMX; S=/tmp/k3-tree-opus-j228b; N=$1; T=/tmp/k3-speed-$N-tree
rm -rf "${T:?}" /tmp/k3-coder-fast-speed-$N; mkdir -p $T; cp -r $S/. $T/
python3 -I $R/dev/k3-work/speed/declared/apply.py $T/lmx-dev/kernel-3/kernel $2 || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-$N $T /tmp/k3-coder-fast-j228b/generations/b/3 data_rows callback running layout_alias >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-$N/log; i=0; sleep 20; while [ $i -lt 150 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done
grep -E "GENERATIONS|FAST-DONE|=== [0-9]|not written|error" $L | head -12 | cut -c1-300
