I=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/interp; M=/tmp/k3-speed-under; G=/home/mtk/k3-tool; ulimit -s 524288
T=/home/mtk/.local/opt/lmx-tcc-jammy/root; CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
rm -rf "${M:?}"; mkdir -p $M/c $M/o; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/; $CC -g -o $M/lmx $M/lmx.c $A || exit 1
printf '%s\n' 'recipe:' '    product: "lmx.c"' '    checks:' > $M/c/recipe.lm2; printf '%s\n' 'Box:' '    a :int 1' 'Box\a := 2' > $M/c/program.lm2
head -1 $G/COMMIT; python3 -I $I/under.py 60 $M/lmx $M/c/recipe.lm2 $M/c $M/c/program.lm2 $M/o; rm -rf "${M:?}"; uptime
