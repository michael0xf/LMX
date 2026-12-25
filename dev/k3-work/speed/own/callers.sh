R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-own; K=$D/src/lmx-dev/kernel-3; ulimit -s 524288; TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root
python3 -I $R/dev/k3-work/speed/own/callers.py /home/mtk/k3-tool/lmx.c $D/cs.c "$1" && $TCC/usr/bin/tcc -B$TCC/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $D/cs $D/cs.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || exit 1
cp /home/mtk/k3-tool/lmx.lmx $D/cs.lmx; mkdir -p $D/ocs; timeout 600 $D/cs $K/recipe.lm2 $K $K/tool-program.lm2 $D/ocs >/dev/null 2>$D/cserr; echo "exit $?"
grep ^calls $D/cserr | sort -k2 -rn | head -14
