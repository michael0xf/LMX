# 229 (96304a03b) and the same with apply.py: generations of the second, the kernel unit of 229 by both tools: instructions and the product byte for byte
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/unit229; ulimit -s 524288; P=/usr/lib/linux-tools/5.15.0-217-generic/perf
T=/tmp/k3-speed-m1-tree; rm -rf "${T:?}" /tmp/k3-coder-fast-speed-m1; mkdir -p $T
git -c safe.directory='*' -C $R archive 96304a03b lmx-dev/kernel-3 lmx-dev/libraries tools seed tests third_party docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md | tar -x -C $T
cp -r $T $T-base
python3 -I $D/apply.py $T/lmx-dev/kernel-3/kernel || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-m1 $T /home/mtk/k3-tool data_rows callback running layout_alias >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-m1/log; i=0; sleep 20; while [ $i -lt 200 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done; grep -E "GENERATIONS|=== [0-9]" $L | cut -c1-120
W=/tmp/k3-speed-m1-w; rm -rf $W; S=$T-base/lmx-dev/kernel-3
for k in old new; do [ $k = old ] && G=/home/mtk/k3-tool || G=/tmp/k3-coder-fast-speed-m1/generations/b/3; mkdir -p $W/$k/out; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/$k/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/$k/lmx $W/$k/lmx.c -latomic -lm || exit 1
  ( cd $W/$k/out && $P stat -x, -e instructions:u -o ../stat ../lmx $S/recipe.lm2 $S $S/tool-program.lm2 . >run.out 2>&1; echo "$k unit exit $? $(awk -F, '/^[0-9]/{printf "%.2f G", $1/1e9}' ../stat)" ); done
for f in lmx.c lmx.lmx; do cmp -s <(tail -n +3 $W/old/out/$f) <(tail -n +3 $W/new/out/$f) && echo "unit $f same" || echo "unit $f differs"; done
rm -rf $W $T-base
