# instructions of an empty program by the tools of NAMEs, gcc -O1, and their products compared. count.sh NAME…
W=/tmp/k3-speed-lc; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288; rm -rf "${W:?}"; mkdir -p $W/src
printf 'Main:\n    return: int\n    run:\n        return: 0\nMain\\run()\n' > $W/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $W/src/recipe.lm2
for n in "$@"; do G=/tmp/k3-coder-fast-speed-$n/generations/b/3; mkdir -p $W/$n/out; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/$n/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/$n/lmx $W/$n/lmx.c -latomic -lm || exit 1
  ( cd $W/$n/out && $P stat -x, -e instructions:u,task-clock -o ../stat ../lmx $W/src/recipe.lm2 $W/src $W/src/program.lm2 . >run.out 2>&1; echo "$n exit $? $(awk -F, '/instructions/{printf "%.2f G", $1/1e9} /task-clock/{printf " %.2f s", $1/1000}' ../stat)" ); done
a=$1; for n in "$@"; do for f in lmx.c lmx.lmx; do cmp -s <(tail -n +3 $W/$a/out/$f) <(tail -n +3 $W/$n/out/$f) && echo "$n $f same as $a" || echo "$n $f differs $(diff <(tail -n +3 $W/$a/out/$f) <(tail -n +3 $W/$n/out/$f) | grep -c '^[<>]')"; done; done
rm -rf "${W:?}"
