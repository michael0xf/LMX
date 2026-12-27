# one program by the tool of 226: the C of its hot method, and where its instructions go (perf annotate by instructions), ours and by hand
R=/mnt/c/Nyasha_Planet/LMX; P=$R/dev/k3-work/cloud-sonnet-3/programs; G=/tmp/k3-opus-t226; M=/tmp/k3-speed-hot; PERF=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/tool; cp $G/lmx.lmx $G/lmx.build $G/lmx.c $M/tool/; /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/tool/lmx $M/tool/lmx.c -latomic -lm || exit 1
# variants are chains: nest, ncsr, cold are edits of cut2.py, storage is cut.sh; applied left to right
for n in hashtab levenshtein; do d=$M/$n; mkdir -p $d/src $d/product $d/o; cp $P/$n.lm2 $d/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $d/src/recipe.lm2
  $M/tool/lmx $d/src/recipe.lm2 $d/src $d/src/program.lm2 $d/product > $d/tool.log 2>&1 || { echo "$n not translated"; continue; }
  /usr/bin/gcc -O2 -w $P/$n.c -lm -o $d/c; ( cd $d/o && $d/c > c.out )
  for chain in $CHAINS; do cp $d/product/lmx.c $d/$chain.c
    for how in $(echo $chain | tr + ' '); do if [ $how = storage ]; then sh $R/dev/k3-work/cloud-sonnet-3/cut.sh storage $d/$chain.c $d/t.c >/dev/null 2>&1; else python3 -I $R/dev/k3-work/speed/programs226/cut2.py $d/$chain.c $d/t.c $how 2>/dev/null; fi; mv $d/t.c $d/$chain.c; done
    /usr/bin/gcc -O2 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $d/$chain $d/$chain.c -latomic -lm 2>$d/err || { echo "$n $chain: no build: $(grep -m1 error $d/err | cut -c1-90)"; continue; }; cp $d/product/lmx.lmx $d/$chain.lmx
    ( cd $d/o && $PERF stat -x, -e instructions:u -o ../$chain.stat ../$chain > $chain.out 2>/dev/null ); a=same; cmp -s $d/o/c.out $d/o/$chain.out || a=DIFFERS
    awk -F, -v n=$n -v h=$chain -v a=$a '/^[0-9]/{printf "%s %s %.2f G %s\n", n, h, $1/1e9, a}' $d/$chain.stat
  done
done
rm -rf "${M:?}"
