# one program by the tool of 226: the C of its hot method, and where its instructions go (perf annotate by instructions), ours and by hand
R=/mnt/c/Nyasha_Planet/LMX; P=$R/dev/k3-work/cloud-sonnet-3/programs; G=/tmp/k3-opus-t226; M=/tmp/k3-speed-hot; PERF=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/tool; cp $G/lmx.lmx $G/lmx.build $G/lmx.c $M/tool/; /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/tool/lmx $M/tool/lmx.c -latomic -lm || exit 1
for n in hashtab levenshtein; do d=$M/$n; mkdir -p $d/src $d/product $d/o; cp $P/$n.lm2 $d/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $d/src/recipe.lm2
  $M/tool/lmx $d/src/recipe.lm2 $d/src $d/src/program.lm2 $d/product > $d/tool.log 2>&1 || { echo "$n not translated"; continue; }
  /usr/bin/gcc -O2 -w $P/$n.c -lm -o $d/c; ( cd $d/o && $PERF stat -x, -e instructions:u -o ../c.stat ../c > c.out 2>/dev/null ); awk -F, -v n=$n '/^[0-9]/{printf "%s by hand %.2f G\n", n, $1/1e9}' $d/c.stat
  for how in nocount nocall cold nocount+storage; do
    case $how in nocount+storage) python3 -I $R/dev/k3-work/speed/programs226/cut2.py $d/product/lmx.c $d/nc.c nocount && sh $R/dev/k3-work/cloud-sonnet-3/cut.sh storage $d/nc.c $d/$how.c;; *) python3 -I $R/dev/k3-work/speed/programs226/cut2.py $d/product/lmx.c $d/$how.c $how;; esac || continue
    same=""
    /usr/bin/gcc -O2 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $d/$how $d/$how.c -latomic -lm || { echo "$how: no build"; continue; }; cp $d/product/lmx.lmx $d/$how.lmx
    ( cd $d/o && $PERF stat -x, -e instructions:u -o ../$how.stat ../$how > $how.out 2>/dev/null ); a=same; cmp -s $d/o/c.out $d/o/$how.out || a=DIFFERS
    awk -F, -v n=$n -v h=$how -v a=$a -v s="$same" '/^[0-9]/{printf "%s %s %.2f G answer %s%s\n", n, h, $1/1e9, a, s}' $d/$how.stat
  done
done
rm -rf "${M:?}"
