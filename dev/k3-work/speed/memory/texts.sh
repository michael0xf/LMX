R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-tab; K=/tmp/k3-tree-opus-in204c/lmx-dev/kernel-3; ulimit -s 524288; T=/home/mtk/.local/opt/lmx-tcc-jammy/root
mkdir -p $D/to
python3 -I $R/dev/k3-work/speed/memory/texts.py /home/mtk/k3-tool/lmx.c $D/tx.c && $T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $D/tx $D/tx.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || exit 1
cp /home/mtk/k3-tool/lmx.lmx $D/tx.lmx; /usr/bin/time -f "user %U elapsed %e" $D/tx $K/recipe.lm2 $K $K/tool-program.lm2 $D/to >/dev/null 2>$D/txerr; echo "exit $?"; grep -a -E "^step|^bytes|^user|^read " $D/txerr; uptime
