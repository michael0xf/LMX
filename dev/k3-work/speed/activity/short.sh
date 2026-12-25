# one ordinary program translated the short way, by activity. $1: the case folder of a short-way acceptance
R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-act/short; C=${1:-/tmp/k3-coder-speed-rows-s/called_reads}; ulimit -s 524288; T=/home/mtk/.local/opt/lmx-tcc-jammy/root
mkdir -p $D/o; G=/tmp/k3-coder-fast-j213/generations/b/3; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $D/ 2>/dev/null
$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -g -o $D/lmx $D/lmx.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || exit 1
/usr/bin/time -f "user %U elapsed %e maxKiB %M" $D/lmx $C/sources/recipe.lm2 $C/sources $C/sources/program.lm2 $D/o >/dev/null 2>$D/err; echo "exit $?"; tail -1 $D/err
python3 -I $R/dev/k3-work/speed/activity/activity.py $D/lmx $C/sources/recipe.lm2 $C/sources $C/sources/program.lm2 $D/o
python3 -I $R/dev/k3-work/speed/own/prof.py $D/lmx $C/sources/recipe.lm2 $C/sources $C/sources/program.lm2 $D/o | head -24
