R=/mnt/c/Nyasha_Planet/LMX; G=/tmp/k3-opus-t225d; M=/tmp/k3-speed-bf; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M/stand $M/stage $M/tool $M/out
ls $G | head; printf '#!/bin/sh\ncp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"\nexit 3\n' > $M/stand/lmx; chmod +x $M/stand/lmx
(cd $R && STAGE=$M/stage sh tools/astra_mcp/native/build.sh $M/stand $M/build >/dev/null 2>&1); [ -f $M/stage/ready ] || { echo "not staged"; exit 1; }
B=$G; [ -f $B/lmx.c ] || B=$(dirname $(find $G -name lmx.c -path "*b/3*" | head -1)); echo $B
cp $B/lmx.lmx $B/lmx.build $M/tool/ && python3 -I $R/dev/k3-work/speed/names/before.py $B/lmx.c $M/counted.c || exit 1
cp $B/lmx.c $M/tool/lmx.c
/usr/bin/gcc -O1 -fno-inline -no-pie -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/tool/lmx $M/counted.c -latomic -lm || exit 1
( cd $M/out && $M/tool/lmx $M/stage/recipe.lm2 $M/stage/src $M/stage/program.lm2 $M/out >run.out 2>err ); echo "exit $?"
nm_of() { nm -n $M/tool/lmx | awk -v a=$1 'BEGIN{v=strtonum(a)} $2 ~ /[tT]/ { if (strtonum("0x" $1) <= v) f=$3; else exit } END {print substr(f,3,70)}'; }
grep -a "^caller" $M/out/err | sort -k3 -rn | head -12 | while read x a n s; do echo "$n same=$s $(nm_of $a)"; done
grep -a "^pair" $M/out/err | sort -k4 -rn | head -10 | while read x a b n; do echo "$n  fill-from $(nm_of $a)  asked-by $(nm_of $b)"; done
rm -rf "${M:?}"
