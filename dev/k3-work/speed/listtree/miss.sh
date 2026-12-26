M=/tmp/k3-speed-lt; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
for n in list bintree; do for k in c new; do
  if [ $k = c ]; then B=$M/$n.c.bin; D=$M; else B=$M/$n-$k/bin; D=$M/$n-$k/out; fi
  ( cd $D && $P stat -x' ' -e instructions:u,cycles:u,L1-dcache-loads:u,L1-dcache-load-misses:u,LLC-loads:u,LLC-load-misses:u $B >/dev/null 2>$M/$n.$k.stat )
  printf '%s %s: ' $n $k; awk 'NF>2 {printf "%s=%s  ", $3, $1}' $M/$n.$k.stat; echo
done; done
