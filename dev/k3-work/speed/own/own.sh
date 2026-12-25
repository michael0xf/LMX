# in WSL: calls and own-time profile of one translation by the tool that stands. own.sh KERNEL3
R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-own; K=${1:?}; T=/home/mtk/.local/opt/lmx-tcc-jammy/root; ulimit -s 524288
cat /home/mtk/k3-tool/COMMIT; mkdir -p $D/o207
$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -g -o $D/b207 /home/mtk/k3-tool/lmx.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || exit 1
cp /home/mtk/k3-tool/lmx.lmx $D/b207.lmx
/usr/bin/time -f "user %U sys %S elapsed %e rssKiB %M" $D/b207 $K/recipe.lm2 $K $K/tool-program.lm2 $D/o207 >$D/log207 2>$D/err207; echo "exit $?"; tail -1 $D/err207; grep -h "text:" $D/log207 | head -1; uptime
KEEP=$D/counts207 sh $R/dev/k3-work/speed/calls.sh /home/mtk/k3-tool $K
python3 -I $R/dev/k3-work/speed/own/prof.py $D/b207 $K/recipe.lm2 $K $K/tool-program.lm2 $D/o207 > $D/profile207.txt; cp $D/profile207.txt $R/dev/k3-work/speed/own/profile-d68226d63.txt; head -75 $D/profile207.txt | cut -c1-190
