# fifth's builder tree (/tmp/k3-fifth-vb) with apply.py: generations from his builder tool, then the start of both
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/reader; T=/tmp/k3-speed-readervb-tree; rm -rf "${T:?}" /tmp/k3-coder-fast-speed-readervb; cp -r /tmp/k3-fifth-vb $T
python3 -I $D/apply.py $T/lmx-dev/kernel-3/kernel || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-readervb $T /tmp/k3-fifth-vbg/b/3 data_rows callback running layout_alias >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-readervb/log; i=0; sleep 30; while [ $i -lt 400 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done; grep -E "GENERATIONS|=== [0-9]+ of" $L
bash $T/tools/lmx_dev/room_wsl.sh bash $R/dev/k3-work/speed/release231/start2.sh /tmp/k3-fifth-vbg/b/3 /tmp/k3-coder-fast-speed-readervb/generations/b/3
