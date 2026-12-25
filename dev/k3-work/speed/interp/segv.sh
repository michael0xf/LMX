# iterate_book, wrapped, by main's own tool (215): does it fall without any change of mine
D=/tmp/k3-speed-wit; T=/home/mtk/.local/opt/lmx-tcc-jammy/root; CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; ulimit -s 524288
R=/mnt/c/Nyasha_Planet/LMX; M=/tmp/k3-speed-main215; G=/home/mtk/k3-tool; rm -rf "${M:?}"; mkdir -p $M/tree $M/o; cat $G/COMMIT
(cd $R && git archive $(cat $G/COMMIT | head -1) lmx-dev tools third_party tests | tar -x -C $M/tree && mkdir -p $M/tree/dev/k3-work/texts/own-count && git show origin/main:dev/k3-work/texts/own-count/own_count.py > $M/tree/dev/k3-work/texts/own-count/own_count.py) || exit 1
K=$M/tree/lmx-dev/kernel-3; c=iterate_book
made=$(python3 -I $M/tree/dev/k3-work/texts/own-count/own_count.py $K/tests $c 2>&1 | tail -1); E=$(printf '%s\n' "$made" | grep "^own_$c.lm2 " | sed 's/.* //; s/.run$//')
LMX_CASE_WAY=short sh $M/tree/tools/lmx_dev/prepare_case.sh $K $M/s $K/tests/own_$c.lm2 "$E\\run" >$M/p 2>&1 && cd $M/o && $G/lmx ../s/recipe.lm2 ../s ../s/program.lm2 . >../t 2>&1 && $CC -o lmx lmx.c $A -lm >../cc 2>&1 || { echo not built; tail -2 $M/t; exit 1; }
cd $M/tree && timeout 60 $M/o/lmx > $M/out 2>$M/err; echo "main's tool: exit $?"; tail -1 $M/out | cut -c1-200; tail -2 $M/err | cut -c1-200
