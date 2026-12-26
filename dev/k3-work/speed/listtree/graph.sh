# sys.toLmx of an Array of Structures: the shared tool (223) and the built one; peak memory of list and bintree; answers compared
M=/tmp/k3-speed-lt-g; R=/mnt/c/Nyasha_Planet/LMX; rm -rf "${M:?}"; mkdir -p $M; ulimit -s 524288
for k in old new; do
  [ $k = old ] && T=/home/mtk/k3-tool/lmx || T=/tmp/k3-coder-fast-speed-lt/generations/b/3/lmx
  d=$M/$k; mkdir -p $d/src $d/out; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $d/src/recipe.lm2; cp $R/dev/k3-work/speed/listtree/graph.lm2 $d/src/program.lm2
  $T $d/src/recipe.lm2 $d/src $d/src/program.lm2 $d/out > $d/tool.log 2>&1 || { echo "$k: not translated"; tail -4 $d/tool.log; continue; }
  /usr/bin/gcc -O2 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $d/bin $d/out/lmx.c -latomic -lm || continue
  cp $d/out/lmx.lmx $d/bin.lmx; ( cd $d/out && $d/bin > $M/$k.txt 2>&1; echo "$k exit $?" )
done
wc -l $M/old.txt $M/new.txt; cmp $M/old.txt $M/new.txt && echo "toLmx: the same bytes"; head -30 $M/old.txt
rm -rf "${M:?}"
