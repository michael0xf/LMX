R=/mnt/c/Nyasha_Planet/LMX; G=/tmp/k3-coder-fast-j228b/generations/b/3; T=/tmp/k3-tree-opus-j228b; W=/tmp/k3-speed-p229q; ulimit -s 524288
rm -rf "${W:?}"; mkdir -p $W/tool $W/unit $W/mix; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/tool/
python3 -I $R/dev/k3-work/speed/circle229/probes.py $W/tool/lmx.c || exit 1
/usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/tool/lmx $W/tool/lmx.c -latomic -lm || exit 1
bash $R/dev/k3-work/speed/carried/input.sh
S=$T/lmx-dev/kernel-3; ( cd $W/unit && ../tool/lmx $S/recipe.lm2 $S $S/tool-program.lm2 . >run.out 2>err; echo "unit $? $(grep lookup err)" )
( cd $W/mix && ../tool/lmx /tmp/k3-speed-mix/recipe.lm2 /tmp/k3-speed-mix/src /tmp/k3-speed-mix/program.lm2 . >run.out 2>err; echo "mix $? $(grep lookup err)" )
rm -rf "${W:?}"
