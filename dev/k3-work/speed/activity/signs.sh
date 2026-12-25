R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-act; K=/tmp/k3-tree-opus-in204c/lmx-dev/kernel-3; ulimit -s 524288; T=/home/mtk/.local/opt/lmx-tcc-jammy/root
mkdir -p $D/om; cat /home/mtk/k3-tool/COMMIT
python3 -I $R/dev/k3-work/speed/activity/intern.py /home/mtk/k3-tool/lmx.c $D/m.c Operations_arena_to_ref_sign_table && $T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $D/m $D/m.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || exit 1
cp /home/mtk/k3-tool/lmx.lmx $D/m.lmx; timeout 900 $D/m $K/recipe.lm2 $K $K/tool-program.lm2 $D/om >/dev/null 2>$D/merr; echo "exit $?"; grep ^intern $D/merr | sort -k2 -rn | head -14
