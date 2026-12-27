# translate_cost.sh: t225d built by gcc -O1 against generation 3 built the same way
R=/mnt/c/Nyasha_Planet/LMX; G=/tmp/k3-coder-fast-speed-j227/generations/b/3; B=/tmp/k3-coder-fast-speed-ca/generations/b/3; M=/tmp/k3-speed-caj; ulimit -s 524288
rm -rf /tmp/k3-speed-ca-src; mkdir -p /tmp/k3-speed-ca-src; (cd /mnt/c/Nyasha_Planet/LMX && git archive d52cb02c7 -o /tmp/k3-speed-ca-src/x.tar) && tar -x -C /tmp/k3-speed-ca-src -f /tmp/k3-speed-ca-src/x.tar && rm /tmp/k3-speed-ca-src/x.tar
rm -rf "${M:?}"; mkdir -p $M/old $M/new; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/old/; cp $B/lmx.c $B/lmx.lmx $B/lmx.build $M/new/
for k in old new; do /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/lmx $M/$k/lmx.c -latomic -lm || exit 1; done
PATH=/usr/lib/linux-tools/5.15.0-217-generic:$PATH sh /tmp/k3-speed-ca-src/tools/lmx_dev/translate_cost.sh $M/old/lmx $M/new/lmx 2>&1
rm -rf "${M:?}"
rm -rf /tmp/k3-speed-ca-src
# the kernel's own unit and the empty program
S=/tmp/k3-speed-ca-tree/lmx-dev/kernel-3; M=/tmp/k3-speed-cae; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; rm -rf "${M:?}"; mkdir -p $M/src
printf 'Main:\n    return: int\n    run:\n        return: 0\nMain\\run()\n' > $M/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $M/src/recipe.lm2
for k in old new; do [ $k = old ] && G=/tmp/k3-coder-fast-speed-j227/generations/b/3 || G=/tmp/k3-coder-fast-speed-ca/generations/b/3; mkdir -p $M/$k/self $M/$k/empty; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/$k/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/lmx $M/$k/lmx.c -latomic -lm || exit 1
  ( cd $M/$k/self && $P stat -x, -e instructions:u -o ../self.stat ../lmx $S/recipe.lm2 $S $S/tool-program.lm2 . >run.out 2>&1 ); ( cd $M/$k/empty && $P stat -x, -e instructions:u -o ../empty.stat ../lmx $M/src/recipe.lm2 $M/src $M/src/program.lm2 . >run.out 2>&1 )
  echo "$k kernel unit $(awk -F, '/^[0-9]/{printf "%.1f G", $1/1e9}' $M/$k/self.stat) empty $(awk -F, '/^[0-9]/{printf "%.2f G", $1/1e9}' $M/$k/empty.stat)"; done
for f in lmx.c lmx.lmx; do cmp -s <(tail -n +3 $M/old/self/$f) <(tail -n +3 $M/new/self/$f) && echo "kernel unit $f same" || echo "kernel unit $f DIFFERS"; done
rm -rf "${M:?}"
