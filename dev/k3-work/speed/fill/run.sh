# one translation of fib(20) by a build of the shared tool's C that counts the fills; names each asker (the chain of the caller's function)
F=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/fill; M=/tmp/k3-speed-fill; G=/home/mtk/k3-tool; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/c $M/o; head -1 $G/COMMIT; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/
python3 -I $F/count.py $G/lmx.c $M/counted.c || exit 1
/usr/bin/gcc -O1 -fno-inline -no-pie -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/lmx $M/counted.c -latomic -lm || exit 1
printf '%s\n' 'recipe:' '    product: "lmx.c"' '    checks:' > $M/c/recipe.lm2
printf '%s\n' 'include: "<stdio.h>"' 'Fib:' '    n :int 0' '    return: int' '    run:' '        if: n < 2' '            return: n' '        return: Fib\run(n - 1) + Fib\run(n - 2)' 'c.printf("%d\n" Fib\run(20))' > $M/c/program.lm2
$M/lmx $M/c/recipe.lm2 $M/c $M/c/program.lm2 $M/o >/dev/null 2>$M/err; echo "exit $?"
grep "^fill " $M/err | sort -k4 -rn | head -10 | while read x a n b; do nm -n $M/lmx | awk -v a=$a -v n=$n -v b=$b 'BEGIN{v=strtonum(a)} $2 ~ /[tT]/ { if (strtonum("0x" $1) <= v) f=$3; else exit } END {printf "%12.1f MB %9d calls  %s\n", b/1048576, n, substr(f,1,70)}'; done
grep "^fill " $M/err | awk '{n+=$3; b+=$4} END {printf "all fills %d calls, %.0f MB\n", n, b/1048576}'
rm -rf "${M:?}"
