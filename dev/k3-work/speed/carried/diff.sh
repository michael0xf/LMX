# j227c with apply.py, through the generations; then one translation of Mix's forms by the old and the new tool: instructions and the C byte for byte
R=/mnt/c/Nyasha_Planet/LMX; S=/tmp/k3-tree-opus-j227c; T=/tmp/k3-speed-ca-tree; M=/tmp/k3-speed-cam; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
bash $R/dev/k3-work/speed/carried/input.sh; rm -rf "${M:?}"; mkdir -p $M
for k in old new; do [ $k = old ] && G=/tmp/k3-coder-fast-speed-j227/generations/b/3 || G=/tmp/k3-coder-fast-speed-ca/generations/b/3; mkdir -p $M/$k/out; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/$k/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/lmx $M/$k/lmx.c -latomic -lm || exit 1
  ( cd $M/$k/out && $P stat -x, -e instructions:u -o ../stat ../lmx /tmp/k3-speed-mix/recipe.lm2 /tmp/k3-speed-mix/src /tmp/k3-speed-mix/program.lm2 . >run.out 2>&1; echo "$k exit $? $(awk -F, '/^[0-9]/{printf "%.1f G", $1/1e9}' ../stat)" ); done
for f in lmx.c lmx.lmx; do echo "== $f"; diff <(tail -n +3 $M/old/out/$f | sed -E 's/_[0-9a-f]{16}\b/_H/g') <(tail -n +3 $M/new/out/$f | sed -E 's/_[0-9a-f]{16}\b/_H/g') > $M/$f.d; echo "lines differing $(grep -c '^[<>]' $M/$f.d)"; grep '^[<>]' $M/$f.d | cut -c1-150; done
rm -rf "${M:?}"
