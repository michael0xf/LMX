# apply_cache.py (fifth): the plain tool of the table (ref231g is 231 without; ntg the table; cacheg table+cache): start and the unit translation, instructions and seconds
W=/tmp/k3-speed-cache; rm -rf "${W:?}"; mkdir -p $W; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288; S=/tmp/k3-tree-opus-j231b/lmx-dev/kernel-3
for k in ref231g ntg cacheg; do G=/tmp/k3-fifth-$k/b/3; mkdir -p $W/$k; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/$k/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/$k/lmx $W/$k/lmx.c -latomic -lm || continue
  cd $W/$k; $P stat -x, -e instructions:u -o s.stat /usr/bin/time -f "%es %MKiB" -o t ./lmx >/dev/null 2>&1; echo "$k start $(awk -F, '/^[0-9]/{printf "%.2f G", $1/1e9}' s.stat) $(tail -1 t)"
  mkdir out; cd out; $P stat -x, -e instructions:u -o u.stat /usr/bin/time -f "%es %MKiB" -o t ../lmx $S/recipe.lm2 $S $S/tool-program.lm2 . >run.out 2>&1; rc=$?; echo "$k unit exit $rc $(awk -F, '/^[0-9]/{printf "%.2f G", $1/1e9}' u.stat) $(tail -1 t)"; done
rm -rf $W
