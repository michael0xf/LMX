D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/gwalk; W=/tmp/k3-speed-gwalk-$$; rm -rf "${W:?}"; ulimit -s 524288
for k in j231b jg1 tg2; do G=/tmp/k3-coder-fast-$k/generations/b/3; [ -x $G/lmx ] || continue; mkdir -p $W/$k; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/$k/
  python3 -I $D/patch.py $W/$k/lmx.c || continue
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/$k/lmx $W/$k/lmx.c $D/walk.c -latomic -lm || continue
  echo "== $k"; cd $W/$k; GW=1 ./lmx 2>&1 | grep -E "walk|copy|misses"; done
rm -rf $W; uptime
