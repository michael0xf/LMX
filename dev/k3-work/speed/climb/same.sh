# 226f against the new tool: the empty program and cloud-sonnet-3's programs, lmx.c (from line 3) and lmx.lmx byte for byte; instructions of the empty one
R=/mnt/c/Nyasha_Planet/LMX; P=$R/dev/k3-work/cloud-sonnet-3/programs; M=/tmp/k3-speed-clsame; PERF=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M
printf 'Main:\n    return: int\n    run:\n        return: 0\nMain\\run()\n' > $M/empty.lm2
for k in old new; do [ $k = old ] && G=/tmp/k3-opus-t226f || G=/tmp/k3-coder-fast-speed-cl/generations/b/3; mkdir -p $M/$k; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/$k/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/lmx $M/$k/lmx.c -latomic -lm || exit 1; done
n_same=0; n=0
for f in $M/empty.lm2 $P/*.lm2; do b=$(basename $f .lm2); n=$((n+1)); for k in old new; do d=$M/$b/$k; mkdir -p $d/src $d/out; cp $f $d/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $d/src/recipe.lm2
  if [ $b = empty ]; then $PERF stat -x, -e instructions:u -o $M/$k.stat $M/$k/lmx $d/src/recipe.lm2 $d/src $d/src/program.lm2 $d/out >/dev/null 2>&1; else $M/$k/lmx $d/src/recipe.lm2 $d/src $d/src/program.lm2 $d/out >/dev/null 2>&1; fi; done
  if [ -s $M/$b/old/out/lmx.c ] && cmp -s <(tail -n +3 $M/$b/old/out/lmx.c) <(tail -n +3 $M/$b/new/out/lmx.c) && cmp -s $M/$b/old/out/lmx.lmx $M/$b/new/out/lmx.lmx; then n_same=$((n_same+1)); else echo "DIFFERS or no output: $b"; fi
  rm -rf "${M:?}/$b"
done
echo "programs the same: $n_same of $n"; for k in old new; do awk -F, -v k=$k '/^[0-9]/{printf "empty %s %.2f G\n", k, $1/1e9}' $M/$k.stat; done; rm -rf "${M:?}"
