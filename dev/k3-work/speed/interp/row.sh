# one row of the second count (dev/k3-work/texts/own-count) built on Linux: the case compiled, its entry run by the interpreter. $1: case
R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-interp; c=$1; T=/home/mtk/.local/opt/lmx-tcc-jammy/root; G=/tmp/k3-coder-fast-j213/generations/b/3
CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; ulimit -s 524288
rm -rf "${D:?}/${c:?}"; mkdir -p $D/tree $D/$c/o
[ -d $D/tree/tools ] || { cd $R && git archive 222390610 lmx-dev tools third_party tests | tar -x -C $D/tree; cp $R/dev/k3-work/texts/own-count/own_count.py $D/own_count.py; }
mkdir -p $D/tree/dev/k3-work/texts/own-count; cp $D/own_count.py $D/tree/dev/k3-work/texts/own-count/
K=$D/tree/lmx-dev/kernel-3
made=$(python3 -I $D/tree/dev/k3-work/texts/own-count/own_count.py $K/tests $c 2>&1 | tail -1); printf "%s\n" "$made" | cut -c1-200
E=$(printf "%s\n" "$made" | grep "^own_$c.lm2 " | sed 's/.* //; s/.run$//'); [ -n "$E" ] || exit 1
LMX_CASE_WAY=short sh $D/tree/tools/lmx_dev/prepare_case.sh $K $D/$c/s $K/tests/own_$c.lm2 "$E\\run" > $D/$c/p 2>&1 || { echo not prepared; tail -3 $D/$c/p; exit 1; }
cd $D/$c/o && $G/lmx ../s/recipe.lm2 ../s ../s/program.lm2 . > ../t 2>&1 || { echo not translated; tail -4 ../t; exit 1; }
$CC -g -o lmx lmx.c $A -lm > ../cc 2>&1 || { echo not compiled; head -3 ../cc; exit 1; }
echo built
