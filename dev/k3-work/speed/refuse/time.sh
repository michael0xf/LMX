# the refused and the accepted ten-line program by the tool of /home/mtk/k3-tool (gcc -O1), then samples of the refused one by an own build with symbols
F=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/refuse; I=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/interp; M=/tmp/k3-speed-refuse; G=/home/mtk/k3-tool; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/c $M/o; cp $F/recipe.lm2 $F/bad.lm2 $F/good.lm2 $M/c/; head -1 $G/COMMIT
for p in good bad; do /usr/bin/time -f "$p user %U elapsed %e maxKiB %M" $G/lmx $M/c/recipe.lm2 $M/c $M/c/$p.lm2 $M/o >$M/$p.out 2>$M/$p.err; echo "exit $?"; tail -1 $M/$p.err; grep -v "bytes taken" $M/$p.out | tail -3 | cut -c1-200; done
cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/; /usr/bin/gcc -O1 -g -no-pie -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/lmx $M/lmx.c -latomic -lm || exit 1
python3 -I $I/many.py 1 $M/lmx $M/c/recipe.lm2 $M/c $M/c/bad.lm2 $M/o
uptime
