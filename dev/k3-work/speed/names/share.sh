R=/mnt/c/Nyasha_Planet/LMX; G=/home/mtk/k3-tool; B=/tmp/k3-coder-fast-speed-kept/generations; M=/tmp/k3-speed-kc; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/old $M/new $M/stand $M/stage
printf '#!/bin/sh\ncp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"\nexit 3\n' > $M/stand/lmx; chmod +x $M/stand/lmx
(cd $R && STAGE=$M/stage sh tools/astra_mcp/native/build.sh $M/stand $M/build >/dev/null 2>&1); [ -f $M/stage/ready ] || { echo "not staged"; exit 1; }
cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/old/; cp $B/b/3/lmx.c $B/b/3/lmx.lmx $B/b/3/lmx.build $M/new/
for k in old new; do /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/lmx $M/$k/lmx.c -latomic -lm || exit 1; done
$P record -q -o $M/perf.data -e cycles:u $M/new/lmx $M/stage/recipe.lm2 $M/stage/src $M/stage/program.lm2 $M/o-new >/dev/null 2>&1; $P report -i $M/perf.data --stdio 2>/dev/null | grep -v "^#" | grep . | head -12 | sed "s/  */ /g" | cut -c1-150
$P annotate -i $M/perf.data --stdio -s $($P report -i $M/perf.data --stdio 2>/dev/null | grep -m1 -o "l_Names_arena_slot_lookup_[0-9a-f]*") 2>/dev/null | grep -E "^ *[0-9]+\.[0-9]+ :" | awk "{split(\$0,a,\" \"); if (a[1]+0 >= 3.0) print}" | cut -c1-90
uptime; rm -rf "${M:?}"
