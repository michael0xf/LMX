R=/mnt/c/Nyasha_Planet/LMX; ulimit -s 524288; W=/tmp/k3-speed-nt; rm -rf "${W:?}"; mkdir -p $W; G=${1:-/tmp/k3-coder-fast-j231b/generations/b/3}
cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/; python3 -I $R/dev/k3-work/speed/names_table/probe.py $W/lmx.c || exit 1
/usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c -latomic -lm || exit 1
cd $W; /usr/bin/time -f "exit %x %M KiB" ./lmx 2>&1 | grep -E "table|KiB" | head -12
printf 'Main:\n    return: int\n    run:\n        return: 0\nMain\\run()\n' > p.lm2; mkdir src out; cp p.lm2 src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > src/recipe.lm2
cd out && /usr/bin/time -f "empty translation exit %x %M KiB" ../lmx ../src/recipe.lm2 ../src ../src/program.lm2 . 2>&1 | grep -E "table|KiB" | head -12
rm -rf $W
