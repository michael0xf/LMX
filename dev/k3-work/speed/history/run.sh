# in WSL: the old tools from the seeds of git beside today's, on one input. sh run.sh WORK (holding seed-<name>/ and in-<name>/)
W=$1; R=/mnt/c/Nyasha_Planet/LMX; T=/home/mtk/.local/opt/lmx-tcc-jammy/root; ulimit -s 524288
for t in $W/seed-*; do n=${t##*seed-}
  $T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $t/lmx $t/lmx.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 -lm >$t/tcc.log 2>&1 || { echo "$n: not built"; continue; }
  for i in $W/in-*; do m=${i##*in-}; K=$i/lmx-dev/kernel-3; rm -rf $W/o; mkdir $W/o
    if /usr/bin/time -f "%U %M" -o $W/time $t/lmx $K/recipe.lm2 $K $K/tool-program.lm2 $W/o >$W/log 2>&1; then
      echo "tool $n input $m: user_s_rssKiB $(tail -n 1 $W/time) $(sh $R/dev/k3-work/speed/calls.sh $t $K 2>&1 | tail -n 1)"
    else
      echo "tool $n input $m: does not translate: $(grep -v '^ *$' $W/log | grep -m2 -v '^every' | tr '\n' ' ' | cut -c1-160)"
    fi
  done
done
for i in $W/in-*; do K=$i/lmx-dev/kernel-3; echo "input ${i##*in-}: $(cat $K/kernel/*.lm2 | wc -l) lines of kernel in $(ls $K/kernel/*.lm2 | wc -l) files"; done
uptime
