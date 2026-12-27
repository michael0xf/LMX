# d52cb02c7 (226) with apply.py, through the generations by the tool of 226f
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-speed-wp-tree
rm -rf "${T:?}" /tmp/k3-coder-fast-speed-wp; mkdir -p $T; (cd $R && git archive d52cb02c7 -o $T/x.tar tools seed third_party lmx-dev) && tar -x -C $T -f $T/x.tar && rm $T/x.tar || exit 1
python3 -I $R/dev/k3-work/speed/climb/apply.py $T/lmx-dev/kernel-3/kernel || exit 1
python3 -I $R/dev/k3-work/speed/waiting/probe.py $T/lmx-dev/kernel-3/kernel || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-wp $T /tmp/k3-opus-t226f data_rows callback >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-wp/log; i=0; sleep 20; while [ $i -lt 90 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done
grep -E "GENERATIONS|FAST-DONE|not written|^--- product|=== [0-9]|refus" $L | cut -c1-200
