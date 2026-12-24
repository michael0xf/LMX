# calls of the kernel's methods in one translation of the kernel by a tool of the generations: count1.sh <generations folder> <out>
R=$1; OUT=$2; T=$R/3; K=${3:-$R/sources}; TCC=$HOME/.local/opt/lmx-tcc-mac/bin/tcc
rm -rf $OUT; mkdir -p $OUT/out
python3 -B dev/k3-work/mac-numbers/tools/instrument_counts_mac.py $T/lmx.c $OUT/c.c > /dev/null || exit 2
$TCC -pthread -D_GNU_SOURCE -o $OUT/c $OUT/c.c 2> $OUT/cc.err || { grep -i error $OUT/cc.err | head -3; exit 2; }
[ ! -f $T/lmx.lmx ] || cp $T/lmx.lmx $OUT/c.lmx
A=$(cd $OUT && pwd); KA=$(cd $K && pwd)
( cd $A/out && CT_OUT=$A/counts $A/c $KA/recipe.lm2 $KA $KA/tool-program.lm2 $A/out > ../log 2>&1 ) || { tail -3 $A/log; exit 2; }
awk 'NR > 1 { all += $1 } END { printf "calls %d\n", all }' $A/counts
