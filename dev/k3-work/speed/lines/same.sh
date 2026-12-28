# the tree of l0 with lines/apply.py, through the generations (l2), and the count beside l0: one base for both
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-speed-l2-tree; rm -rf "${T:?}" /tmp/k3-coder-fast-speed-l2; cp -r /tmp/k3-speed-l0-tree $T
python3 -I $R/dev/k3-work/speed/lines/apply.py $T/lmx-dev/kernel-3/kernel || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-l2 $T /home/mtk/k3-tool data_rows callback running layout_alias >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-l2/log; i=0; sleep 20; while [ $i -lt 200 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done
grep -E "GENERATIONS|FAST-DONE|=== [0-9]" $L | cut -c1-160
bash $R/dev/k3-work/speed/lines/count.sh l0 l2
