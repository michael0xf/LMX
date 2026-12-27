# translate_cost.sh: t225d built by gcc -O1 against generation 3 built the same way
R=/mnt/c/Nyasha_Planet/LMX; G=/tmp/k3-opus-t225d; B=/tmp/k3-coder-fast-speed-idx/generations/b/3; M=/tmp/k3-speed-idxj; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/old $M/new; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/old/; cp $B/lmx.c $B/lmx.lmx $B/lmx.build $M/new/
for k in old new; do /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/lmx $M/$k/lmx.c -latomic -lm || exit 1; done
PATH=/usr/lib/linux-tools/5.15.0-217-generic:$PATH sh $R/tools/lmx_dev/translate_cost.sh $M/old/lmx $M/new/lmx 2>&1
S=/tmp/k3-speed-idx-tree/lmx-dev/kernel-3; P=/usr/lib/linux-tools/5.15.0-217-generic/perf
for k in old new; do mkdir -p $M/self-$k; ( cd $M/self-$k && $P stat -x, -e instructions:u -o $M/$k.self $M/$k/lmx $S/recipe.lm2 $S $S/tool-program.lm2 $M/self-$k >run.out 2>run.err ) || echo "$k self failed"; awk -F, -v k=$k '/^[0-9]/{print "self", k, "instructions", $1}' $M/$k.self; done
for f in lmx.c lmx.lmx; do [ "$(tail -n +3 $M/self-old/$f | md5sum)" = "$(tail -n +3 $M/self-new/$f | md5sum)" ] && echo "self $f: the same after line 2" || { echo "self $f DIFFERS"; diff <(tail -n +3 $M/self-old/$f) <(tail -n +3 $M/self-new/$f) | head -5 | cut -c1-200; }; done
rm -rf "${M:?}"
