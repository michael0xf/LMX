R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-act; K=/tmp/k3-tree-opus-in204c/lmx-dev/kernel-3; ulimit -s 524288; T=/home/mtk/.local/opt/lmx-tcc-jammy/root
mkdir -p $D/oy; cat /home/mtk/k3-tool/COMMIT
python3 -I $R/dev/k3-work/speed/activity/verify_signs.py /tmp/k3-coder-fast-speed-signs-tree/generations/b/3/lmx.c $D/y.c && $T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $D/y $D/y.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || exit 1
cp /tmp/k3-coder-fast-speed-signs-tree/generations/b/3/lmx.lmx $D/y.lmx; timeout 900 $D/y $K/recipe.lm2 $K $K/tool-program.lm2 $D/oy >/dev/null 2>$D/yerr; echo "exit $?"; grep -E "^(verify|mismatch)" $D/yerr
