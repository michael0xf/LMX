# the Commander's translation (sources of 223's day) by the tool of 223 and of 225 under callgrind: instructions and calls by method
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/growth225; M=/tmp/k3-speed-gr; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M/src $M/t223 $M/t225 $M/stand $M/stage
(cd $R && git archive 12b521d1f -o $M/x.tar lmx-dev tools docs seed third_party) && tar -x -C $M/src -f $M/x.tar && rm $M/x.tar
for f in lmx.c lmx.lmx lmx.build; do (cd $R && git show 12b521d1f:seed/linux/$f) > $M/t223/$f 2>/dev/null || cp /tmp/k3-opus-t225d/$f $M/t223/$f; cp /tmp/k3-opus-t225d/$f $M/t225/$f; done
printf '#!/bin/sh\ncp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"\nexit 3\n' > $M/stand/lmx; chmod +x $M/stand/lmx
(cd $M/src && STAGE=$M/stage sh docs/com.mtk.map/lmx_commander/native/build.sh $M/stand/lmx $M/b >/dev/null 2>&1); [ -f $M/stage/ready ] || { echo "not staged"; exit 1; }
for k in 223 225; do
  timeout 600 /usr/bin/gcc -O1 -w -c $D/hook.c -o $M/hook.o && /usr/bin/gcc -O1 -fno-inline -no-pie -w -finstrument-functions -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/t$k/lmx $M/t$k/lmx.c -x none $M/hook.o -latomic -lm || exit 1
  mkdir -p $M/o$k; ( cd $M/o$k && timeout 900 $M/t$k/lmx $M/stage/recipe.lm2 $M/stage/src $M/stage/program.lm2 $M/o$k >run.out 2>run.err ); echo "$k exit $?"
  grep -a "^call " $M/o$k/run.err | while read x a c; do echo "$a $c"; done > $M/$k.raw; nm -n $M/t$k/lmx | awk '$2 ~ /[tT]/ {print $1, $3}' > $M/$k.nm; python3 -I $D/names.py $M/$k.nm $M/$k.raw > $M/$k.tsv; awk -v k=$k "{c+=\$2} END {printf \"%s calls %.1f M\\n\", k, c/1e6}" $M/$k.tsv
done
python3 -I $D/diff.py $M/223.tsv $M/225.tsv
rm -rf "${M:?}"
