# in WSL: the small product P0 by the tool that stands, its hand-made cut P1 (helper's cut.py), the steps of 201 starts of P1
R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-start; T=/home/mtk/.local/opt/lmx-tcc-jammy/root; K=$R/lmx-dev/kernel-3
TCC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -pthread -D_GNU_SOURCE -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1"
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; ulimit -s 524288
mkdir -p $D/p0 $D/p1 $D/st
[ -f $D/src/recipe.lm2 ] || sh $R/tools/lmx_dev/prepare_case.sh $K $D/src $K/tests/fold_bases.lm2 'FoldBases\run' >/dev/null || exit 1
/home/mtk/k3-tool/lmx $D/src/recipe.lm2 $D/src $D/src/program.lm2 $D/p0 >$D/translate.out 2>&1 || { tail -3 $D/translate.out; exit 1; }
N=$(grep -o 'kernel_end[)]* *= *[0-9]*' $D/p0/lmx.c | tail -n 1 | tr -dc 0-9); echo "kernel_end $N"
python3 -I $R/dev/k3-work/helper/share0/cut.py $D/p0/lmx.lmx $N $D/p1/lmx.lmx
sed -E 's/(kernel_end[)]* *= *)[0-9]+/\10/' $D/p0/lmx.c > $D/p1/lmx.c
python3 -I $R/dev/k3-work/speed/startsmall/steps.py $D/p1/lmx.c $D/st/lmx.c || exit 1
cp $D/p1/lmx.lmx $D/st/lmx.lmx
$TCC -o $D/p1/lmx $D/p1/lmx.c $ATOMIC -lm && $TCC -o $D/st/lmx $D/st/lmx.c $ATOMIC -lm || exit 1
cd $D/p1 && ./lmx >/dev/null 2>&1; echo "P1 exit $?"
cd $D/st; : > all; i=0; while [ $i -lt 201 ]; do ./lmx >/dev/null 2>>all; i=$((i+1)); done
python3 -I - all <<'PY'
import sys, collections
v = collections.defaultdict(list)
for l in open(sys.argv[1]):
    p = l.split()
    if p and p[0] == "step": v[p[1]].append(int(p[2]))
for n, a in v.items():
    a.sort(); print("%8d us  %s  (quarter %d, three quarters %d, n %d)" % (a[len(a)//2], n, a[len(a)//4], a[3*len(a)//4], len(a)))
PY
# the whole process, 201 starts, by the shell's own counter
cd $D/p1; b=$(date +%s%N); i=0; while [ $i -lt 201 ]; do ./lmx >/dev/null 2>&1; i=$((i+1)); done; e=$(date +%s%N); echo "whole process $(( (e-b)/201000 )) us a start"
b=$(date +%s%N); i=0; while [ $i -lt 201 ]; do /bin/true; i=$((i+1)); done; e=$(date +%s%N); echo "/bin/true $(( (e-b)/201000 )) us a start"
uptime
