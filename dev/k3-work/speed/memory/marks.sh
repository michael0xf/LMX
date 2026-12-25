R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-tab; K=/tmp/k3-tree-opus-in204c/lmx-dev/kernel-3; ulimit -s 524288; T=/home/mtk/.local/opt/lmx-tcc-jammy/root
mkdir -p $D/mo
python3 -I $R/dev/k3-work/speed/memory/marks.py /home/mtk/k3-tool/lmx.c $D/mk.c && $T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $D/mk $D/mk.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || exit 1
cp /home/mtk/k3-tool/lmx.lmx $D/mk.lmx; /usr/bin/time -f "user %U elapsed %e" $D/mk $K/recipe.lm2 $K $K/tool-program.lm2 $D/mo >/dev/null 2>$D/mkerr; echo "exit $?"; grep -a -E "^documents|^depth|^depth-of|^size|^big|^user" $D/mkerr; uptime
