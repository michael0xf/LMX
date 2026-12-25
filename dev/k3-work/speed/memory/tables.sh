R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-tab; K=/tmp/k3-tree-opus-in204c/lmx-dev/kernel-3; ulimit -s 524288; T=/home/mtk/.local/opt/lmx-tcc-jammy/root
mkdir -p $D/o; cat /home/mtk/k3-tool/COMMIT
python3 -I $R/dev/k3-work/speed/memory/tables.py /home/mtk/k3-tool/lmx.c $D/t.c && $T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $D/t $D/t.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || exit 1
cp /home/mtk/k3-tool/lmx.lmx $D/t.lmx; $D/t $K/recipe.lm2 $K $K/tool-program.lm2 $D/o >/dev/null 2>$D/err; echo "exit $?"
grep -E "^(make|widen)" $D/err | awk '$1=="make" && $4>100000 || $1=="widen" && $4>100000' | head -30; echo "makes $(grep -c ^make $D/err) widens $(grep -c ^widen $D/err)"
cat $K/kernel/*.lm2 $K/*.lm2 | wc -c
