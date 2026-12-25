R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-own; K=$D/src/lmx-dev/kernel-3; ulimit -s 524288; TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root
python3 -I $R/dev/k3-work/speed/found/probe.py /home/mtk/k3-tool/lmx.c $D/p.c && $TCC/usr/bin/tcc -B$TCC/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $D/p $D/p.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || exit 1
cp /home/mtk/k3-tool/lmx.lmx $D/p.lmx; rm -rf $D/op; mkdir $D/op; timeout 600 $D/p $K/recipe.lm2 $K $K/tool-program.lm2 $D/op >$D/plog 2>$D/perr; echo "exit $?"
tail -30 $D/perr
