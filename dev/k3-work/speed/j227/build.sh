# the tool of j227c, through the generations by the tool of 226f
S=/tmp/k3-tree-opus-j227c; T=/tmp/k3-speed-j227-tree
rm -rf "${T:?}" /tmp/k3-coder-fast-speed-j227; mkdir -p $T; cp -r $S/. $T/
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-j227 $T /tmp/k3-opus-t226f data_rows callback >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-j227/log; i=0; sleep 20; while [ $i -lt 110 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done
grep -E "GENERATIONS|FAST-DONE|=== [0-9]" $L | cut -c1-200
