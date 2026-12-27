# instructions by method, the tool of 223 (seed/linux on main) against the candidate of 225, over the Commander and astra_mcp; perf samples by instructions
R=/mnt/c/Nyasha_Planet/LMX; M=/tmp/k3-speed-c225; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M/t223 $M/t225 $M/stand
git -C $R show origin/main:seed/linux/lmx.c > $M/t223/lmx.c; for f in lmx.lmx lmx.build; do git -C $R show origin/main:seed/linux/$f > $M/t223/$f 2>/dev/null || cp /tmp/k3-opus-t225d/$f $M/t223/$f; done
cp /tmp/k3-opus-t225d/lmx.c /tmp/k3-opus-t225d/lmx.lmx /tmp/k3-opus-t225d/lmx.build $M/t225/
for k in 223 225; do /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/t$k/lmx $M/t$k/lmx.c -latomic -lm || { echo "build $k failed"; exit 1; }; done
printf '#!/bin/sh\ncp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"\nexit 3\n' > $M/stand/lmx; chmod +x $M/stand/lmx
for n in astra_mcp commander; do mkdir -p $M/$n
  if [ $n = astra_mcp ]; then (cd $R && STAGE=$M/$n sh tools/astra_mcp/native/build.sh $M/stand $M/b-$n >/dev/null 2>&1); else (cd $R && STAGE=$M/$n sh docs/com.mtk.map/lmx_commander/native/build.sh $M/stand/lmx $M/b-$n >/dev/null 2>&1); fi
  [ -f $M/$n/ready ] || { echo "$n not staged"; continue; }
  for k in 223 225; do mkdir -p $M/o$k-$n; $P stat -x, -e instructions:u -o $M/stat $M/t$k/lmx $M/$n/recipe.lm2 $M/$n/src $M/$n/program.lm2 $M/o$k-$n >/dev/null 2>&1; echo "$n $k exit $? instructions $(awk -F, '/^[0-9]/ {print $1}' $M/stat)"; done
done
rm -rf "${M:?}"
