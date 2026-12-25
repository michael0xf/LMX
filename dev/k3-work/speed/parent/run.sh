R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-parent; T=/home/mtk/.local/opt/lmx-tcc-jammy/root; ulimit -s 524288; K=${1:?kernel-3 to translate}
mkdir -p $D/out
python3 -I $R/dev/k3-work/speed/parent/walk.py /home/mtk/k3-tool/lmx.c $D/w.c && $T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $D/w $D/w.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || exit 1
cp /home/mtk/k3-tool/lmx.lmx $D/w.lmx; $D/w $K/recipe.lm2 $K $K/tool-program.lm2 $D/out >$D/log 2>$D/err; echo "exit $?"; head -1 $D/log | cut -c1-120
awk '/^site /{n+=$2; s+=$4; if ($6>m) m=$6; e+=$8; es+=$10} END {printf "stores %d steps %d mean %.2f max %d; empty %d (%.1f%%), steps of the empty %d; walks left %d steps %d\n", n, s, s/n, m, e, 100*e/n, es, n-e, s-es}' $D/err
grep ^site $D/err | sort -k2 -rn; grep ^cycles $D/err
