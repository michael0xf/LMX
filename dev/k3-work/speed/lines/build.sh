# join229 as it stands (only read) and the same with apply scripts of this folder: generations of the patched copy, then the empty program's count. build.sh NAME [apply…]
R=/mnt/c/Nyasha_Planet/LMX; J=/mnt/c/Nyasha_Planet/worktrees/join229; N=$1; shift; T=/tmp/k3-speed-$N-tree
rm -rf "${T:?}" /tmp/k3-coder-fast-speed-$N; mkdir -p $T; (cd $J && tar -c lmx-dev/kernel-3 lmx-dev/libraries tools seed tests third_party docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md) 2>/dev/null | tar -x -C $T
for a in "$@"; do python3 -I $R/dev/k3-work/speed/$a $T/lmx-dev/kernel-3/kernel || exit 1; done
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-$N $T /home/mtk/k3-tool data_rows callback running layout_alias >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-$N/log; i=0; sleep 20; while [ $i -lt 200 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done
grep -E "GENERATIONS|FAST-DONE|=== [0-9]|not written" $L | head -8 | cut -c1-200
