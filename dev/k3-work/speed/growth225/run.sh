# the Commander's translation (sources of 223's day) by the tool of 223 and of 225 under callgrind: instructions and calls by method
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/growth225; M=/tmp/k3-speed-gr; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M/src $M/t223 $M/t225 $M/stand $M/stage
(cd $R && git archive 12b521d1f -o $M/x.tar lmx-dev tools docs seed third_party) && tar -x -C $M/src -f $M/x.tar && rm $M/x.tar
for f in lmx.c lmx.lmx lmx.build; do (cd $R && git show 12b521d1f:seed/linux/$f) > $M/t223/$f 2>/dev/null || cp /tmp/k3-opus-t225d/$f $M/t223/$f; cp /tmp/k3-opus-t225d/$f $M/t225/$f; done
printf '#!/bin/sh\ncp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"\nexit 3\n' > $M/stand/lmx; chmod +x $M/stand/lmx
(cd $M/src && STAGE=$M/stage sh docs/com.mtk.map/lmx_commander/native/build.sh $M/stand/lmx $M/b >/dev/null 2>&1); [ -f $M/stage/ready ] || { echo "not staged"; exit 1; }
for k in 223 225; do
  timeout 600 /usr/bin/gcc -O1 -fno-inline -g -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/t$k/lmx $M/t$k/lmx.c -latomic -lm || exit 1
  mkdir -p $M/o$k; ( cd $M/o$k && timeout 1500 valgrind --tool=callgrind --callgrind-out-file=$M/cg.$k --max-stackframe=64000000 $M/t$k/lmx $M/stage/recipe.lm2 $M/stage/src $M/stage/program.lm2 $M/o$k >run.out 2>run.err ); echo "$k exit $?"
  python3 -I $D/parse.py $M/cg.$k > $M/$k.tsv; awk -v k=$k '{a+=$2; c+=$3} END {printf "%s instructions %.2f G, calls %.1f M\n", k, a/1e9, c/1e6}' $M/$k.tsv
done
awk 'NR==FNR {o[$1]=$2; oc[$1]=$3; next} {n[$1]=$2; nc[$1]=$3} END {for (k in n) print n[k]-o[k], o[k]+0, n[k], oc[k]+0, nc[k], k; for (k in o) if (!(k in n)) print -o[k], o[k], 0, oc[k], 0, k}' $M/223.tsv $M/225.tsv | sort -rn > $M/diff
echo "== the methods that grew most (instructions G: 223 -> 225; calls M)"; head -16 $M/diff | awk '{printf "+%.2f  %.2f -> %.2f   calls %.1f -> %.1f   %s\n", $1/1e9, $2/1e9, $3/1e9, $4/1e6, $5/1e6, substr($6,3,70)}'
echo "== the methods that shrank most"; tail -5 $M/diff | awk '{printf "%.2f  %.2f -> %.2f   %s\n", $1/1e9, $2/1e9, $3/1e9, substr($6,3,70)}'
awk '{ if ($1 > 0) up += $1; else down += $1 } END {printf "sum of growth %.2f G, of shrinking %.2f G\n", up/1e9, down/1e9}' $M/diff
cp $M/diff /tmp/k3-speed-growth.diff; cp $M/cg.225 /tmp/k3-speed-growth.cg225; rm -rf "${M:?}"
