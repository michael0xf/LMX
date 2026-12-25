R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-mem; K=/tmp/k3-tree-opus-in204b/lmx-dev/kernel-3; ulimit -s 524288; T=/home/mtk/.local/opt/lmx-tcc-jammy/root
mkdir -p $D/o
python3 -I $R/dev/k3-work/speed/memory/who.py /home/mtk/k3-tool/lmx.c $D/m.c && $T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $D/m $D/m.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || exit 1
cp /home/mtk/k3-tool/lmx.lmx $D/m.lmx; /usr/bin/time -f "peak KiB %M" $D/m $K/recipe.lm2 $K $K/tool-program.lm2 $D/o >/dev/null 2>$D/err; echo "exit $?"; cat /home/mtk/k3-tool/COMMIT
grep -E "^all|^peak" $D/err; grep ^mem $D/err | sort -k2 -rn | grep -E 'Arena_|-> Arena' | head -10; grep -E '^library' $D/err; grep ^top $D/err | sort -k2 -rn | head -12

#$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -g -o $D/g /home/mtk/k3-tool/lmx.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 && cp /home/mtk/k3-tool/lmx.lmx $D/g.lmx
# python3 -I $R/dev/k3-work/speed/memory/phase.py $D/g $K/recipe.lm2 $K $K/tool-program.lm2 $D/o
