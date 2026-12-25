R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-own; K=$D/src/lmx-dev/kernel-3; ulimit -s 524288; TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root
python3 -I $R/dev/k3-work/speed/own/askers.py /home/mtk/k3-tool/lmx.c $D/a.c && $TCC/usr/bin/tcc -B$TCC/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $D/a $D/a.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || exit 1
cp /home/mtk/k3-tool/lmx.lmx $D/a.lmx; rm -rf $D/oa; mkdir $D/oa; timeout 600 $D/a $K/recipe.lm2 $K $K/tool-program.lm2 $D/oa >$D/alog 2>$D/aerr; echo "exit $?"
grep ^sample-asks $D/aerr
awk '/^ask /{a+=$2; g+=$4} END {printf "all asks %d, asked again by the same invocation %d\n", a, g}' $D/aerr
grep ^ask $D/aerr | sort -k2 -rn | head -14
