S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/157713184807/scratchpad; I=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/interp; M=/tmp/k3-speed-start; G=/tmp/k3-coder-fast-j217/generations/b/3
T=/home/mtk/.local/opt/lmx-tcc-jammy/root; CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/b $M/o; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/b/; $CC -g -o $M/b/lmx $M/b/lmx.c $A || exit 1
C=/tmp/k3-speed-others/static_rules/s; [ -f $C/program.lm2 ] || { echo "no case"; exit 1; }
wc -c $M/b/lmx.lmx
for i in 1 2 3; do /usr/bin/time -f "whole run user %U elapsed %e maxKiB %M" $M/b/lmx $C/recipe.lm2 $C $C/program.lm2 $M/o >/dev/null 2>$M/e; echo "exit $?"; tail -1 $M/e; done
python3 -I $I/start.py 60 $M/b/lmx $C/recipe.lm2 $C $C/program.lm2 $M/o
python3 -I /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/memory/tables.py $M/b/lmx.c $M/b/t.c && $CC -o $M/b/t $M/b/t.c $A && cp $M/b/lmx.lmx $M/b/t.lmx && $M/b/t $C/recipe.lm2 $C $C/program.lm2 $M/o >/dev/null 2>$M/terr; grep -c ^widen $M/terr; grep -E "^(make|widen)" $M/terr | head -20
uptime
