# the start of the tool (no arguments) and the translation of a small program; acc.tsv at the end of the load
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/account; W=/tmp/k3-speed-acc; ulimit -s 524288; rm -rf "${W:?}"; mkdir -p $W/src $W/out; G=/tmp/k3-coder-fast-j231b/generations/b/3
cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/; python3 -I $D/patch.py $W/lmx.c || exit 1
/usr/bin/gcc -O1 -g -fno-omit-frame-pointer -fno-optimize-sibling-calls -no-pie -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c $D/acc.c -latomic -lm || exit 1
cd $W; /usr/bin/time -f "exit %x, %M KiB resident" ./lmx 2>&1 | grep -E "counts|resident"
python3 -I $D/report.py $W $W/lmx
printf 'Main:\n    return: int\n    run:\n        return: 0\nMain\\run()\n' > p.lm2; cp p.lm2 src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > src/recipe.lm2
cd out && /usr/bin/time -f "small translation exit %x, %M KiB" ../lmx ../src/recipe.lm2 ../src ../src/program.lm2 . 2>&1 | grep -E "counts|translation exit"
cp $W/acc.tsv /tmp/k3-speed-acc-start.tsv; cp $W/lmx /tmp/k3-speed-acc-lmx
