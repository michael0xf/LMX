R=$(pwd)/build/mac-numbers; G=$1; N=$2; M=$3; D=$R/pr/$N; TCC=$HOME/.local/opt/lmx-tcc-mac/bin/tcc
rm -rf $D; mkdir -p $D/s/test $D/s/numbers $D/d
cp dev/k3-work/mac-numbers/kernel-3/tests/$N.lm2 $D/s/test/; cp lmx-dev/libraries/numbers/*.lm2 $D/s/numbers/; cp dev/k3-work/mac-numbers/libraries/numbers/*.lm2 $D/s/numbers/; cp -R $G/sources/kernel $D/s/kernel
printf '%s\\run()\n' $M > $D/s/program.lm2; printf 'recipe:\n    packages: numbers\n    program: test\n    product: "lmx.c"\n    checks:\n' > $D/s/recipe.lm2
( cd $D/d && $G/3/lmx $D/s/recipe.lm2 $D/s $D/s/program.lm2 $D/d > run.out 2>&1 ); code=$?
[ $code = 0 ] || { echo "$N: tool exit $code: $(grep -v '^$' $D/d/run.out | head -2 | tr '\n' ' ')"; exit 0; }
$TCC -pthread -D_GNU_SOURCE -I$(pwd)/third_party/lmx_c99_compact/vendor/decnumber -o $D/d/probe $D/d/lmx.c 2> $D/cc.err || { echo "$N: TinyCC: $(grep error $D/cc.err | head -2)"; exit 0; }
cp $D/d/lmx.lmx $D/d/probe.lmx; $D/d/probe > $D/probe.out 2>&1; echo "$N: run exit $?"
