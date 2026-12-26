# the same two programs, their C with the name rows apart: cycles, L1 misses, seconds. After run.sh
M=/tmp/k3-speed-lt; R=/mnt/c/Nyasha_Planet/LMX; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
for n in list bintree; do
  d=$M/$n-pool; mkdir -p $d/out; cp $M/$n-new/out/lmx.lmx $M/$n-new/out/lmx.build $d/out/ 2>/dev/null
  python3 -I $R/dev/k3-work/speed/listtree/pool.py $M/$n-new/out/lmx.c $d/out/lmx.c || exit 1
  /usr/bin/gcc -O2 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $d/bin $d/out/lmx.c -latomic -lm || exit 1
  cp $d/out/lmx.lmx $d/bin.lmx
  for k in new pool; do ( cd $M/$n-$k/out && $P stat -x' ' -e task-clock,cycles:u,L1-dcache-load-misses:u $M/$n-$k/bin >$M/$n.$k.answer 2>$M/$n.$k.stat ); printf '%s %s answer %s: ' $n $k "$(cat $M/$n.$k.answer)"; awk 'NF>2 {printf "%s=%s  ", $3, $1}' $M/$n.$k.stat; echo; done
done
uptime
