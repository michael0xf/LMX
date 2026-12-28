# the probe (an Array in the root, then a call of a method) and its twin with an int, by the tools of NAMEs: seconds, instructions, the C. probe.sh NAME…
W=/tmp/k3-speed-pr; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288; rm -rf "${W:?}"; mkdir -p $W/arr $W/int
printf 'Probe:\n    return: int\n    run:\n        return: 7\nnumbers :[]int [3 5 7]\nProbe\\run()\n' > $W/arr/program.lm2
printf 'Probe:\n    return: int\n    run:\n        return: 7\nnumbers :int 3\nProbe\\run()\n' > $W/int/program.lm2
mkdir -p $W/call $W/alone $W/fixed; printf 'Probe:\n    return: int\n    run:\n        return: 7\nProbe\\run()\n' > $W/call/program.lm2; printf 'numbers :[]int [3 5 7]\n' > $W/alone/program.lm2; printf 'Probe:\n    return: int\n    run:\n        return: 7\nnumbers :[3]int [3 5 7]\nProbe\\run()\n' > $W/fixed/program.lm2
for d in call alone fixed; do printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $W/$d/recipe.lm2; done
for d in arr int; do printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $W/$d/recipe.lm2; done
for n in "$@"; do G=/tmp/k3-coder-fast-speed-$n/generations/b/3; mkdir -p $W/$n; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/$n/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/$n/lmx $W/$n/lmx.c -latomic -lm || exit 1
  for d in call int alone arr fixed; do mkdir -p $W/$n/$d; ( cd $W/$n/$d && timeout 300 $P stat -x, -e instructions:u,task-clock -o ../$d.stat ../lmx $W/$d/recipe.lm2 $W/$d $W/$d/program.lm2 . >run.out 2>&1; echo "$n $d exit $? $(awk -F, '/instructions/{printf "%.2f G", $1/1e9} /task-clock/{printf " %.2f s", $1/1000}' ../$d.stat)" ); done; done
a=$1; for n in "$@"; do for d in call int alone arr fixed; do cmp -s <(tail -n +3 $W/$a/$d/lmx.c) <(tail -n +3 $W/$n/$d/lmx.c) && echo "$n $d lmx.c same as $a" || echo "$n $d lmx.c differs $(diff <(tail -n +3 $W/$a/$d/lmx.c) <(tail -n +3 $W/$n/$d/lmx.c) | grep -c '^[<>]')"; done; done
rm -rf "${W:?}"
