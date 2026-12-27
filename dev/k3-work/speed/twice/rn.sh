# instructions of opus' program (the whole kernel walked) by coder's rootneed tool, gcc -O1, beside t226
R=/mnt/c/Nyasha_Planet/LMX; M=/tmp/k3-speed-rn; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M/src
cp $R/dev/k3-work/astra-web/books/s2499/04a.lm2 $M/src/program.lm2; printf '\nProbe\\run()\n' >> $M/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $M/src/recipe.lm2
for k in rn 226; do [ $k = rn ] && G=/tmp/k3-coder-rn/gens/b/3 || G=/tmp/k3-opus-t226; mkdir -p $M/$k/out; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/$k/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/lmx $M/$k/lmx.c -latomic -lm || exit 1
  ( cd $M/$k/out && $P stat -x, -e instructions:u -o ../stat ../lmx $M/src/recipe.lm2 $M/src $M/src/program.lm2 . >run.out 2>run.err ); echo "$k exit $? instructions $(awk -F, '/^[0-9]/{print $1}' $M/$k/stat)"
done
cmp $M/rn/out/lmx.c $M/226/out/lmx.c && echo "same C" || echo "C differs (tools of different kernels write their own C)"
rm -rf "${M:?}"
