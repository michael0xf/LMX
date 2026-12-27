# what differs between the two tools' outputs of one program: the changed lines of lmx.c (from line 3) and lmx.lmx
R=/mnt/c/Nyasha_Planet/LMX; M=/tmp/k3-speed-cld; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M
for k in old new; do [ $k = old ] && G=/tmp/k3-opus-t226f || G=/tmp/k3-coder-fast-speed-cl/generations/b/3; mkdir -p $M/$k/src $M/$k/out $M/$k/tool; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/$k/tool/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/tool/lmx $M/$k/tool/lmx.c -latomic -lm || exit 1
  cp $R/dev/k3-work/cloud-sonnet-3/programs/hashtab.lm2 $M/$k/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $M/$k/src/recipe.lm2
  $M/$k/tool/lmx $M/$k/src/recipe.lm2 $M/$k/src $M/$k/src/program.lm2 $M/$k/out > $M/$k/run.out 2>&1; echo "$k exit $? $(ls $M/$k/out | tr '\n' ' ')"; done
for f in lmx.c lmx.lmx; do diff <(tail -n +3 $M/old/out/$f | sed -E 's/_[0-9a-f]{16}\b/_H/g') <(tail -n +3 $M/new/out/$f) > /dev/null; diff <(tail -n +3 $M/old/out/$f) <(tail -n +3 $M/new/out/$f) > $M/$f.diff; echo "$f: lines $(wc -l < $M/old/out/$f) -> $(wc -l < $M/new/out/$f), changed $(grep -c '^[<>]' $M/$f.diff)"; grep '^>' $M/$f.diff | cut -c1-110 | head -14; done
rm -rf "${M:?}"
