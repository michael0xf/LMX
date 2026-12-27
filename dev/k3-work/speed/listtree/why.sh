# list and bintree, the new tool against the C by hand: instructions, cycles, L1 misses, and the hottest function's instructions with their share of the cycles
M=/tmp/k3-speed-lt; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
for n in list bintree; do for k in c new; do
  if [ $k = c ]; then B=$M/$n.c.bin; D=$M; else B=$M/$n-$k/bin; D=$M/$n-$k/out; fi
  ( cd $D && $P stat -x, -e instructions:u,cycles:u,L1-dcache-load-misses:u $B >/dev/null 2>$M/$n.$k.stat ); printf '%s %s: ' $n $k; awk -F, '{printf "%s=%s  ", $3, $1}' $M/$n.$k.stat; echo
done; done
for n in list bintree; do
  ( cd $M/$n-new/out && $P record -q -o $M/$n.data -e cycles:u $M/$n-new/bin >/dev/null 2>&1 )
  f=$($P report -i $M/$n.data --stdio 2>/dev/null | grep -v '^#' | grep . | head -1 | awk '{print $NF}')
  echo "== $n: $f"; $P annotate -i $M/$n.data --stdio -s $f 2>/dev/null | grep -E "^ *[0-9]+\.[0-9]+ :" | head -90 | cut -c1-110
done
