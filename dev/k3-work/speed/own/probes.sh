R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-own; K=/tmp/k3-tree-opus-in204/lmx-dev/kernel-3; ulimit -s 524288; T=/home/mtk/.local/opt/lmx-tcc-jammy/root
python3 -I $R/dev/k3-work/speed/own/probes.py /home/mtk/k3-tool/lmx.c $D/pr.c && $T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $D/pr $D/pr.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || exit 1
cp /home/mtk/k3-tool/lmx.lmx $D/pr.lmx; mkdir -p $D/opr; $D/pr $K/recipe.lm2 $K $K/tool-program.lm2 $D/opr >/dev/null 2>$D/prerr; echo "exit $?"; cat /home/mtk/k3-tool/COMMIT; grep -E "^(hits|misses|asks)" $D/prerr
