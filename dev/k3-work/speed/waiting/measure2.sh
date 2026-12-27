# instructions of an empty program: the climb tool against the probe; the self-translation compared
R=/mnt/c/Nyasha_Planet/LMX; M=/tmp/k3-speed-wpm; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M/src; S=/tmp/k3-speed-wl-tree/lmx-dev/kernel-3
printf 'Main:\n    return: int\n    run:\n        return: 0\nMain\\run()\n' > $M/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $M/src/recipe.lm2
for k in climb probe; do [ $k = climb ] && G=/tmp/k3-coder-fast-speed-cl/generations/b/3 || G=/tmp/k3-coder-fast-speed-wl/generations/b/3; mkdir -p $M/$k/out $M/$k/self; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/$k/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/lmx $M/$k/lmx.c -latomic -lm || exit 1
  ( cd $M/$k/out && $P stat -x, -e instructions:u -o ../stat ../lmx $M/src/recipe.lm2 $M/src $M/src/program.lm2 . >run.out 2>&1 ); echo "$k exit $? empty $(awk -F, '/^[0-9]/{printf "%.2f G", $1/1e9}' $M/$k/stat)"
  ( cd $M/$k/self && $M/$k/lmx $S/recipe.lm2 $S $S/tool-program.lm2 . >run.out 2>&1 ) || echo "$k self failed"
done
for f in lmx.c lmx.lmx; do cmp -s <(tail -n +3 $M/climb/self/$f) <(tail -n +3 $M/probe/self/$f) && echo "self $f same" || echo "self $f DIFFERS"; done
W=$M/row; mkdir -p $W/src/lib; printf "Holder:\n    x :@Later 0\n" > $W/src/lib/a.lm2; printf "Later:\n    y :int 7\nMain:\n    return: int\n    run:\n        return: 0\nMain\\\\run()\n" > $W/src/program.lm2; printf "recipe:\n    product: \"lmx.c\"\n    program: lib\n    checks:\n" > $W/src/recipe.lm2
for k in climb probe; do mkdir -p $W/$k; $M/$k/lmx $W/src/recipe.lm2 $W/src $W/src/program.lm2 $W/$k > $W/$k/run.out 2>&1; echo "row $k exit $?"; grep -a -B2 -A2 "Later" $W/$k/lmx.lmx | head -12; done
cmp -s $W/climb/lmx.lmx $W/probe/lmx.lmx && echo "row lmx.lmx same" || echo "row lmx.lmx DIFFERS"; echo "row lmx.c changed lines: $(diff <(tail -n +3 $W/climb/lmx.c) <(tail -n +3 $W/probe/lmx.c) | grep -c "^[<>]")"; diff <(tail -n +3 $W/climb/lmx.c) <(tail -n +3 $W/probe/lmx.c) | grep "Later\|Holder" | head -5
rm -rf "${M:?}"
