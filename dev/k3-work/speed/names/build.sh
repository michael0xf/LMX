# the kernel of a705e6c4e (the shared tool's) with apply.py, through the generations
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-speed-kept-tree
rm -rf "${T:?}" /tmp/k3-coder-fast-speed-kept; mkdir -p $T; cd $R; git archive a705e6c4e -o $T/x.tar lmx-dev tools seed third_party; tar -x -C $T -f $T/x.tar; rm $T/x.tar
python3 -I $R/dev/k3-work/speed/names/apply.py $T/lmx-dev/kernel-3/kernel || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-kept $T - data_rows callback >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-kept/log; i=0; sleep 20; while [ $i -lt 90 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done
grep -E "GENERATIONS|FAST-DONE|not written|^--- product|=== [0-9]" $L | cut -c1-200
