# the join of 225 with apply.py, through the generations
R=/mnt/c/Nyasha_Planet/LMX; J=/mnt/c/Nyasha_Planet/worktrees/join225; T=/tmp/k3-speed-kept225-tree
rm -rf "${T:?}" /tmp/k3-coder-fast-speed-kept225; mkdir -p $T; (cd $R && git archive origin/main -o $T/x.tar tools seed third_party) && tar -x -C $T -f $T/x.tar && rm $T/x.tar; mkdir -p $T/lmx-dev; cp -r $J/lmx-dev/kernel-3 $J/lmx-dev/libraries $T/lmx-dev/ 2>/dev/null; cp -r $J/lmx-dev/kernel-3 $T/lmx-dev/ ; [ -d $J/tools ] && cp -r $J/tools/. $T/tools/
python3 -I $R/dev/k3-work/speed/names/apply.py $T/lmx-dev/kernel-3/kernel || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-kept225 $T /tmp/k3-opus-t225d data_rows callback >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-kept225/log; i=0; sleep 20; while [ $i -lt 90 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done
grep -E "GENERATIONS|FAST-DONE|not written|^--- product|=== [0-9]|refus" $L | cut -c1-200
