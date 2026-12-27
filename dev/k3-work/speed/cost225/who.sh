# instructions by method, the tool of 223 (seed/linux on main) against the candidate of 225, over the Commander and astra_mcp; perf samples by instructions
R=/mnt/c/Nyasha_Planet/LMX; M=/tmp/k3-speed-c225; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M/t223 $M/t225 $M/stand
git -C $R show origin/main:seed/linux/lmx.c > $M/t223/lmx.c; for f in lmx.lmx lmx.build; do git -C $R show origin/main:seed/linux/$f > $M/t223/$f 2>/dev/null || cp /tmp/k3-opus-t225d/$f $M/t223/$f; done
cp /tmp/k3-opus-t225d/lmx.c /tmp/k3-opus-t225d/lmx.lmx /tmp/k3-opus-t225d/lmx.build $M/t225/
for k in 225; do python3 -I $R/dev/k3-work/speed/cost225/who.py $M/t$k/lmx.c $M/t$k/counted.c || exit 1; /usr/bin/gcc -O1 -fno-inline -no-pie -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/t$k/lmx $M/t$k/counted.c -latomic -lm || { echo "build $k failed"; exit 1; }; done
printf '#!/bin/sh\ncp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"\nexit 3\n' > $M/stand/lmx; chmod +x $M/stand/lmx
mkdir -p $M/commander $M/o; (cd $R && STAGE=$M/commander sh docs/com.mtk.map/lmx_commander/native/build.sh $M/stand/lmx $M/b >/dev/null 2>&1); [ -f $M/commander/ready ] || { echo "not staged"; exit 1; }
( cd $M/o && $M/t225/lmx $M/commander/recipe.lm2 $M/commander/src $M/commander/program.lm2 $M/o >run.out 2>err ); echo "exit $?"
grep -a "^wh " $M/o/err | sort -k3 -rn | while read x a n len pairs; do f=$(nm -n $M/t225/lmx | awk -v a=$a 'BEGIN{v=strtonum(a)} $2 ~ /[tT]/ { if (strtonum("0x" $1) <= v) f=$3; else exit } END {print substr(f,3,60)}'); echo "calls $n mean-length $((len / n)) new-(body,name) $pairs  $f"; done
rm -rf "${M:?}"
