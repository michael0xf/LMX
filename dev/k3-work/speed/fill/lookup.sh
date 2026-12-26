# one translation of fib(20) by a build of the shared tool's C that counts the fills; names each asker (the chain of the caller's function)
F=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/fill; M=/tmp/k3-speed-fill; G=/home/mtk/k3-tool; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/c $M/o; head -1 $G/COMMIT; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/
python3 -I $F/../activity/intern.py $G/lmx.c $M/counted.c Names_arena_slot_lookup || exit 1
/usr/bin/gcc -O1 -fno-inline -no-pie -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/lmx $M/counted.c -latomic -lm || exit 1
printf '%s\n' 'recipe:' '    product: "lmx.c"' '    checks:' > $M/c/recipe.lm2
printf '%s\n' 'include: "<stdio.h>"' 'Fib:' '    n :int 0' '    return: int' '    run:' '        if: n < 2' '            return: n' '        return: Fib\run(n - 1) + Fib\run(n - 2)' 'c.printf("%d\n" Fib\run(20))' > $M/c/program.lm2
$M/lmx $M/c/recipe.lm2 $M/c $M/c/program.lm2 $M/o >/dev/null 2>$M/err; echo "exit $?"
grep "^intern " $M/err | sort -k2 -rn | head -25
grep "^intern " $M/err | awk '{n+=$2} END {print "all", n}'
rm -rf "${M:?}"
