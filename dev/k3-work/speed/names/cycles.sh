R=/mnt/c/Nyasha_Planet/LMX; G=/home/mtk/k3-tool; B=/tmp/k3-coder-fast-speed-kept/generations; M=/tmp/k3-speed-kc; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/old $M/new $M/stand $M/stage
printf '#!/bin/sh\ncp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"\nexit 3\n' > $M/stand/lmx; chmod +x $M/stand/lmx
(cd $R && STAGE=$M/stage sh tools/astra_mcp/native/build.sh $M/stand $M/build >/dev/null 2>&1); [ -f $M/stage/ready ] || { echo "not staged"; exit 1; }
cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/old/; cp $B/b/3/lmx.c $B/b/3/lmx.lmx $B/b/3/lmx.build $M/new/
for k in old new; do /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/lmx $M/$k/lmx.c -latomic -lm || exit 1; done
for r in 1 2 3 4; do for k in old new; do mkdir -p $M/o-$k; $P stat -x, -e task-clock,cycles:u,instructions:u,L1-dcache-load-misses:u -o $M/stat $M/$k/lmx $M/stage/recipe.lm2 $M/stage/src $M/stage/program.lm2 $M/o-$k >/dev/null 2>&1; printf '%s %s: ' $r $k; awk -F, '/^[0-9]/ {printf "%s=%s  ", $3, $1}' $M/stat; echo; done; done
uptime; rm -rf "${M:?}"
