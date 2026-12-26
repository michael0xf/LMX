I=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/interp; M=/tmp/k3-speed-distinct; G=/home/mtk/k3-tool; ulimit -s 524288
T=/home/mtk/.local/opt/lmx-tcc-jammy/root; CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
rm -rf "${M:?}"; mkdir -p $M/c $M/o $M/x; cp $G/lmx.lmx $G/lmx.build $G/lmx.c $M/; python3 -I $I/distinct.py $G/lmx.c $M/x/x.c && $CC -o $M/lmx $M/x/x.c $A || exit 1
printf '%s\n' 'recipe:' '    product: "lmx.c"' '    checks:' > $M/c/recipe.lm2; printf '%s\n' 'Box:' '    a :int 1' 'Box\a := 2' > $M/c/program.lm2
$M/lmx $M/c/recipe.lm2 $M/c $M/c/program.lm2 $M/o >/dev/null 2>$M/err; echo "exit $?"; grep ^names $M/err; rm -rf "${M:?}"
