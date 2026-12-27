# the row by the tool with lequal
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/lequal/rows; G=/tmp/k3-coder-fast-speed-le/generations/b/3; M=/tmp/k3-speed-row; rm -rf "${M:?}"; mkdir -p $M/src $M/out; ulimit -s 524288
(cat $D/counted_lequal.lm2; echo; echo 'CountedLequal\run()') > $M/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $M/src/recipe.lm2
$G/lmx $M/src/recipe.lm2 $M/src $M/src/program.lm2 $M/out > $M/tool.log 2>&1 || { head -8 $M/tool.log; exit 1; }
gcc -O2 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/l2 $M/out/lmx.c -latomic -lm || exit 1
cp $M/out/lmx.lmx $M/l2.lmx; (cd $M && ./l2); echo "row exit $? ; pieced loops: $(grep -c 'size_t lm_q' $M/out/lmx.c)"
rm -rf "${M:?}"
