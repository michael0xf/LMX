# the translation of tools/astra_mcp by the shared tool's C with the counters; callers named
R=/mnt/c/Nyasha_Planet/LMX; M=/tmp/k3-speed-names; G=/home/mtk/k3-tool; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M/stand $M/stage $M/tool
printf '#!/bin/sh\ncp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"\nexit 3\n' > $M/stand/lmx; chmod +x $M/stand/lmx
(cd $R && STAGE=$M/stage sh tools/astra_mcp/native/build.sh $M/stand $M/build >/dev/null 2>&1); [ -f $M/stage/ready ] || { echo "not staged"; exit 1; }
cp $G/lmx.lmx $G/lmx.build $M/tool/; cp $G/lmx.c $M/tool/lmx.c; cat $G/COMMIT
python3 -I $R/dev/k3-work/speed/names/count.py $G/lmx.c $M/counted.c || exit 1
/usr/bin/gcc -O1 -fno-inline -no-pie -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/tool/lmx $M/counted.c -latomic -lm || exit 1
mkdir $M/out; ( cd $M/out && $M/tool/lmx $M/stage/recipe.lm2 $M/stage/src $M/stage/program.lm2 $M/out >run.out 2>err ); echo "exit $?"
grep -a "^all" $M/out/err
grep -a "^by " $M/out/err | sort -k3 -rn | while read x a n y same z own; do f=$(nm -n $M/tool/lmx | awk -v a=$a 'BEGIN{v=strtonum(a)} $2 ~ /[tT]/ { if (strtonum("0x" $1) <= v) f=$3; else exit } END {print f}'); echo "$n same=$same own=$own ${f:2:75}"; done | head -20
rm -rf "${M:?}"
