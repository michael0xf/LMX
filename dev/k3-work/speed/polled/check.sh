# the program of cases and the matrix and sieve of cloud-sonnet-3: answers, seconds and instructions, the base tool against the tool with pieces
M=/tmp/k3-speed-pl; R=/mnt/c/Nyasha_Planet/LMX; P=$R/dev/k3-work/cloud-sonnet-3/programs; PERF=/usr/lib/linux-tools/5.15.0-217-generic/perf; rm -rf "${M:?}"; mkdir -p $M; ulimit -s 524288
NEW=/tmp/k3-coder-fast-speed-pl/generations/b/3/lmx; BASE=$1
for n in count matmul sieve mergesort; do
  f=$P/$n.lm2; [ $n = count ] && f=$R/dev/k3-work/speed/polled/count.lm2
  for k in base new; do
    [ $k = base ] && T=$BASE || T=$NEW
    d=$M/$n-$k; mkdir -p $d/src $d/out; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $d/src/recipe.lm2; cp $f $d/src/program.lm2
    $T $d/src/recipe.lm2 $d/src $d/src/program.lm2 $d/out > $d/tool.log 2>&1 || { echo "$n $k: not translated"; tail -3 $d/tool.log; continue; }
    /usr/bin/gcc -O2 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $d/bin $d/out/lmx.c -latomic -lm || { echo "$n $k: C does not build"; continue; }
    cp $d/out/lmx.lmx $d/bin.lmx
    ( cd $d/out && $PERF stat -x' ' -e instructions:u,task-clock $d/bin > $M/$n.$k.out 2> $M/$n.$k.stat ); echo "$n $k exit $? answer $(head -c 80 $M/$n.$k.out) $(awk 'NF>2 {printf "%s=%s ", $3, $1}' $M/$n.$k.stat)"
  done
  cmp -s $M/$n.base.out $M/$n.new.out && echo "$n: same answer" || echo "$n: ANSWERS DIFFER"
done
grep -c "lm_q" $M/matmul-new/out/lmx.c $M/count-new/out/lmx.c
