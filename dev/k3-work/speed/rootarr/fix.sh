# r2 = r0 with the new apply.py; generations; then block_address and the probes against r0, lmx.c and lmx.lmx
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/rootarr; T=/tmp/k3-speed-r2-tree; rm -rf "${T:?}" /tmp/k3-coder-fast-speed-r2; ulimit -s 524288
mkdir -p $T; (cd /tmp/k3-speed-r0-tree && tar -c lmx-dev/kernel-3 lmx-dev/libraries tools seed tests third_party docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md) | tar -x -C $T
python3 -I $D/apply.py $T/lmx-dev/kernel-3/kernel || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-r2 $T /tmp/k3-coder-fast-speed-r0/generations/b/3 data_rows callback >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-r2/log; i=0; sleep 20; while [ $i -lt 100 ] && ! grep -q FAST-DONE $L; do sleep 5; i=$((i+1)); done
grep -E "GENERATIONS|FAST-DONE|=== [0-9]|refused" $L | head -5 | cut -c1-160; grep -q "GENERATIONS EQUAL" $L || exit 1
S=/tmp/k3-coder-speed-ra-a/block_address/sources; W=/tmp/k3-speed-fx; rm -rf $W
for G in r0 r2; do mkdir -p $W/$G/b; ( cd $W/$G/b && /tmp/k3-coder-fast-speed-$G/generations/b/3/lmx $S/recipe.lm2 $S $S/program.lm2 . >run.out 2>&1; echo "$G block_address $? $(wc -l < lmx.c) $(wc -l < lmx.lmx)" ); done
diff <(tail -n +3 $W/r0/b/lmx.c) <(tail -n +3 $W/r2/b/lmx.c) | grep -c '^[<>]'; cmp -s <(tail -n +3 $W/r0/b/lmx.lmx) <(tail -n +3 $W/r2/b/lmx.lmx) && echo "block_address lmx.lmx same"
rm -rf $W; bash $D/probe.sh r0 r2
