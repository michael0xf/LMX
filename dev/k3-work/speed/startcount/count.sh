# callgrind of the translation of an empty program by the shared tool's own C (228, 6a9eb0ed1), gcc -O1 -g
W=/tmp/k3-speed-sc; rm -rf "${W:?}"; mkdir -p $W/tool $W/src $W/out; cp /home/mtk/k3-tool/lmx.c /home/mtk/k3-tool/lmx.lmx /home/mtk/k3-tool/lmx.build $W/tool/; ulimit -s 524288
/usr/bin/gcc -O1 -g -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/tool/lmx $W/tool/lmx.c -latomic -lm || exit 1
printf 'Main:\n    return: int\n    run:\n        return: 0\nMain\\run()\n' > $W/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $W/src/recipe.lm2
cd $W/out; valgrind --tool=callgrind --compress-strings=no --compress-pos=no --max-stackframe=10000000 --main-stacksize=524288000 --callgrind-out-file=$W/cg $W/tool/lmx $W/src/recipe.lm2 $W/src $W/src/program.lm2 . >run.out 2>&1; echo "exit $?"
python3 -I /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/startcount/calls.py $W/cg; cp $W/cg /tmp/k3-speed-sc.callgrind; rm -rf "${W:?}"
