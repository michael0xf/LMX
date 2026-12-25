# quiet window (25 December): user seconds of a translation of in204b by the tools of 207, of 207 with two shares, and of 208
D=/tmp/k3-speed-quiet; R=/mnt/c/Nyasha_Planet; T=/home/mtk/.local/opt/lmx-tcc-jammy/root; ulimit -s 524288
K=/tmp/k3-tree-opus-in204b/lmx-dev/kernel-3; A=/tmp/k3-coder-fast-j207/generations/b/3/lmx; C=/home/mtk/k3-tool/lmx
rm -rf $D; mkdir -p $D/tree $D/o $D/b
cp -r $R/worktrees/join207/lmx-dev $D/tree/
(cd $D/tree/lmx-dev && patch -s -p1 < $R/LMX/dev/k3-work/speed/among2/on-207.patch && patch -s -p1 < $R/LMX/dev/k3-work/speed/thunks/on-207.patch) || { echo "patches do not apply"; exit 1; }
$A $D/tree/lmx-dev/kernel-3/recipe.lm2 $D/tree/lmx-dev/kernel-3 $D/tree/lmx-dev/kernel-3/tool-program.lm2 $D/b >$D/build.log 2>&1 || { echo build failed; tail -3 $D/build.log; exit 1; }
$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $D/b/lmx $D/b/lmx.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 || exit 1
date +%H:%M:%S; uptime
for i in 1 2 3; do for w in A:$A B:$D/b/lmx C:$C; do [ $(date +%H%M) -ge 0540 ] && break 2
  rm -rf $D/o; mkdir $D/o; /usr/bin/time -f "${w%%:*} user %U elapsed %e" ${w#*:} $K/recipe.lm2 $K $K/tool-program.lm2 $D/o >$D/run.log 2>$D/time.log || echo "${w%%:*} exit $?"; tail -1 $D/time.log
done; done
date +%H:%M:%S; uptime
