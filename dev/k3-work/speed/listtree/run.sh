# list and bintree of cloud-sonnet-3: the C by hand, the shared tool (223), the tool with mac-opus' parts; gcc -O2, processor seconds; answers compared
R=/mnt/c/Nyasha_Planet/LMX; P=$R/dev/k3-work/cloud-sonnet-3/programs; M=/tmp/k3-speed-lt; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M
NEW=/tmp/k3-coder-fast-speed-lt/generations/b/3/lmx; OLD=/home/mtk/k3-tool/lmx
for n in list bintree; do
  /usr/bin/gcc -O2 -w $P/$n.c -o $M/$n.c.bin || exit 1
  for k in old new; do
    [ $k = old ] && T=$OLD || T=$NEW
    d=$M/$n-$k; mkdir -p $d/src $d/out; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $d/src/recipe.lm2; cp $P/$n.lm2 $d/src/program.lm2
    $T $d/src/recipe.lm2 $d/src $d/src/program.lm2 $d/out > $d/tool.log 2>&1 || { echo "$n $k: not translated"; tail -3 $d/tool.log; continue; }
    /usr/bin/gcc -O2 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $d/bin $d/out/lmx.c -latomic -lm || echo "$n $k: C does not build"
    cp $d/out/lmx.lmx $d/bin.lmx
  done
  for r in 1 2 3; do /usr/bin/time -f "%U" -a -o $M/$n.c.t $M/$n.c.bin >> $M/$n.c.out; for k in old new; do ( cd $M/$n-$k/out && /usr/bin/time -f "%U" -a -o $M/$n.$k.t $M/$n-$k/bin >> $M/$n.$k.out 2>$M/$n.$k.err ); done; done
  for k in c old new; do echo "$n $k: $(sort -n $M/$n.$k.t | tr '\n' ' ') answers: $(sort -u $M/$n.$k.out | tr '\n' ' ' | cut -c1-60)"; done
done
uptime
