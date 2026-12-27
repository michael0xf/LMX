# the self-build's translation: each tool translates its own kernel's sources; instructions
R=/mnt/c/Nyasha_Planet/LMX; M=/tmp/k3-speed-sf; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M
S225=/mnt/c/Nyasha_Planet/worktrees/join225/lmx-dev/kernel-3; S226=/tmp/k3-tree-opus-j226/lmx-dev/kernel-3
for k in 225d 226; do [ $k = 225d ] && S=$S225 || S=$S226; mkdir -p $M/$k/out; cp /tmp/k3-opus-t$k/lmx.c /tmp/k3-opus-t$k/lmx.lmx /tmp/k3-opus-t$k/lmx.build $M/$k/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/lmx $M/$k/lmx.c -latomic -lm || exit 1
  ( cd $M/$k/out && $P stat -x, -e instructions:u -o ../stat ../lmx $S/recipe.lm2 $S $S/tool-program.lm2 . >run.out 2>run.err ); echo "$k exit $? instructions $(awk -F, '/^[0-9]/{print $1}' $M/$k/stat) text $(cat $S/kernel/*.lm2 | wc -c)"; grep -a "every method" $M/$k/out/run.out | head -1
done
rm -rf "${M:?}"
