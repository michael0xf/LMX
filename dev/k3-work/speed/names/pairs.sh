# FOR A QUIET WINDOW (after the table of 225): t225d (gcc -O1) against the kept table over the join of 225 (gcc -O1), three pairs in turn over astra_mcp and
# the Commander: cycles, task-clock, instructions, L1 misses; ends by itself (about 15 minutes). Needs names/build225.sh run before (generation 3 stays in /tmp)
R=/mnt/c/Nyasha_Planet/LMX; G=/tmp/k3-opus-t225d; B=/tmp/k3-coder-fast-speed-kept225/generations/b/3; M=/tmp/k3-speed-pairs; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
[ -f $B/lmx.c ] || { echo "no $B: run build225.sh"; exit 1; }
rm -rf "${M:?}"; mkdir -p $M/old $M/new $M/stand
cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/old/; cp $B/lmx.c $B/lmx.lmx $B/lmx.build $M/new/
for k in old new; do timeout 600 /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/lmx $M/$k/lmx.c -latomic -lm || exit 1; done
printf '#!/bin/sh\ncp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"\nexit 3\n' > $M/stand/lmx; chmod +x $M/stand/lmx
mkdir -p $M/astra_mcp $M/commander
(cd $R && STAGE=$M/astra_mcp sh tools/astra_mcp/native/build.sh $M/stand $M/b1 >/dev/null 2>&1); (cd $R && STAGE=$M/commander sh docs/com.mtk.map/lmx_commander/native/build.sh $M/stand/lmx $M/b2 >/dev/null 2>&1)
uptime
for n in astra_mcp commander; do [ -f $M/$n/ready ] || { echo "$n not staged"; continue; }
  for r in 1 2 3; do for k in old new; do mkdir -p $M/o$k-$n; timeout 900 $P stat -x, -e task-clock,cycles:u,instructions:u,L1-dcache-load-misses:u -o $M/stat $M/$k/lmx $M/$n/recipe.lm2 $M/$n/src $M/$n/program.lm2 $M/o$k-$n >/dev/null 2>&1; printf '%s %s %s: ' $n $r $k; awk -F, '/^[0-9]/ {printf "%s=%s  ", $3, $1}' $M/stat; echo; done; done
done
uptime; rm -rf "${M:?}"
