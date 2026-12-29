# seconds of ntg and cacheg, in turn, five times each: the start, then the cache misses once if perf gives them
W=/tmp/k3-speed-cs; rm -rf "${W:?}"; mkdir -p $W; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
for k in ntg cacheg; do mkdir $W/$k; cp /tmp/k3-fifth-$k/b/3/lmx.c /tmp/k3-fifth-$k/b/3/lmx.lmx /tmp/k3-fifth-$k/b/3/lmx.build $W/$k/; /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/$k/lmx $W/$k/lmx.c -latomic -lm || exit 1; done
for i in 1 2 3 4 5; do for k in ntg cacheg; do cd $W/$k; /usr/bin/time -f "$k start run $i %es user %Us" ./lmx >/dev/null 2>t.err; grep "start run" t.err; done; done
for k in ntg cacheg; do cd $W/$k; $P stat -x, -e L1-dcache-load-misses:u,LLC-load-misses:u,cycles:u -o m.stat ./lmx >/dev/null 2>&1; echo "$k $(awk -F, 'NF>2 && $3!=""{printf "%s=%s ", $3, $1}' m.stat)"; done
uptime; rm -rf $W
