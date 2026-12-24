R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-fd; rm -rf $D; mkdir -p $D/out; ulimit -s 524288; TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root
G=${G:-/tmp/k3-coder-fast-j198/generations/b/3}; K=/tmp/k3-tree-opus-in198/lmx-dev/kernel-3; ls $K/recipe.lm2 $K/tool-program.lm2 || exit 1
python3 -I $R/dev/k3-work/speed/found/probe.py $G/lmx.c $D/p.c $FN && $TCC/usr/bin/tcc -B$TCC/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $D/p $D/p.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || exit 1
cp $G/lmx.lmx $D/p.lmx; $D/p $K/recipe.lm2 $K $K/tool-program.lm2 $D/out >$D/log 2>$D/err; echo "exit $?"; grep -E "^site|^all" $D/err | sort -k2 -rn
