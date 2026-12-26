# instructions of the three builds, and where the new build spends them (perf record, own symbols). After run.sh
M=/tmp/k3-speed-lt; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
for n in list bintree; do
  for k in c old new; do
    if [ $k = c ]; then B=$M/$n.c.bin; D=$M; else B=$M/$n-$k/bin; D=$M/$n-$k/out; fi
    ( cd $D && $P stat -x' ' -e instructions:u $B >/dev/null 2>$M/$n.$k.stat ); printf '%s %s instructions %s\n' $n $k "$(grep -a instructions $M/$n.$k.stat | cut -d' ' -f1)"
  done
  ( cd $M/$n-new/out && $P record -q -o $M/$n.data -e instructions:u $M/$n-new/bin >/dev/null 2>&1 )
  echo "== $n new, by function"; $P report -i $M/$n.data --stdio 2>/dev/null | grep -v '^#' | grep . | head -12 | sed 's/  */ /g' | cut -c1-200
done
