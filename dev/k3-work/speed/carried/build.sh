# j227c with apply.py, through the generations; then one translation of Mix's forms by the old and the new tool: instructions and the C byte for byte
R=/mnt/c/Nyasha_Planet/LMX; S=/tmp/k3-tree-opus-j227c; T=/tmp/k3-speed-ca-tree; M=/tmp/k3-speed-cam; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
rm -rf "${T:?}" /tmp/k3-coder-fast-speed-ca; mkdir -p $T; cp -r $S/. $T/
python3 -I $R/dev/k3-work/speed/carried/apply.py $T/lmx-dev/kernel-3/kernel || exit 1
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-ca $T /tmp/k3-coder-fast-speed-j227/generations/b/3 data_rows callback >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-ca/log; i=0; sleep 20; while [ $i -lt 110 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done
grep -E "GENERATIONS|FAST-DONE|=== [0-9]|not written" $L | cut -c1-200; grep -q "GENERATIONS EQUAL" $L || exit 1
bash $R/dev/k3-work/speed/carried/input.sh; rm -rf "${M:?}"; mkdir -p $M
for k in old new; do [ $k = old ] && G=/tmp/k3-coder-fast-speed-j227/generations/b/3 || G=/tmp/k3-coder-fast-speed-ca/generations/b/3; mkdir -p $M/$k/out; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/$k/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/lmx $M/$k/lmx.c -latomic -lm || exit 1
  ( cd $M/$k/out && $P stat -x, -e instructions:u -o ../stat ../lmx /tmp/k3-speed-mix/recipe.lm2 /tmp/k3-speed-mix/src /tmp/k3-speed-mix/program.lm2 . >run.out 2>&1; echo "$k exit $? $(awk -F, '/^[0-9]/{printf "%.1f G", $1/1e9}' ../stat)" ); done
# the program carries the kernel itself: its changed methods differ; the program's own part is compared through the old tool's sources
S2=$S/lmx-dev/kernel-3; for k in old new; do mkdir -p $M/self-$k; ( cd $M/self-$k && $M/$k/lmx $S2/recipe.lm2 $S2 $S2/tool-program.lm2 . >run.out 2>&1 ) || echo "$k self failed"; done
for f in lmx.c lmx.lmx; do cmp -s <(tail -n +3 $M/self-old/$f) <(tail -n +3 $M/self-new/$f) && echo "self $f same" || echo "self $f DIFFERS"; done
diff <(tail -n +3 $M/old/out/lmx.c) <(tail -n +3 $M/new/out/lmx.c) > $M/mix.diff; echo "mix lmx.c changed lines $(grep -c '^[<>]' $M/mix.diff), in carried or its struct: $(grep -c 'carried_' $M/mix.diff)"; cmp -s $M/old/out/lmx.lmx $M/new/out/lmx.lmx && echo "mix lmx.lmx same" || echo "mix lmx.lmx DIFFERS"
rm -rf "${M:?}"
