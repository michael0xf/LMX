# variants of the locality hash on 223's C: the walks of the table (mean, longest) on fib(20), then 15 alternated runs of the plain builds. GROUP SKIP SLOT
F=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed; M=/tmp/k3-speed-var; G=/home/mtk/k3-tool; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/c $M/t
printf '%s\n' 'recipe:' '    product: "lmx.c"' '    checks:' > $M/c/recipe.lm2
printf '%s\n' 'include: "<stdio.h>"' 'Fib:' '    n :int 0' '    return: int' '    run:' '        if: n < 2' '            return: n' '        return: Fib\run(n - 1) + Fib\run(n - 2)' 'c.printf("%d\n" Fib\run(20))' > $M/c/program.lm2
cc() { /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $1 $2 -latomic -lm || exit 1; }
for v in "old" "7 2 5" "5 0 5" "6 1 5" "7 1 6" "4 0 4" "8 1 7"; do
  n=v$(echo $v | tr -d ' '); mkdir -p $M/t/$n/ch; cp $G/lmx.lmx $G/lmx.build $G/lmx.c $M/t/$n/; cp $G/lmx.lmx $G/lmx.build $G/lmx.c $M/t/$n/ch/
  if [ "$v" = old ]; then cp $G/lmx.c $M/$n.c; else python3 -I $F/fill/hash.py $G/lmx.c $M/$n.c $v >/dev/null || exit 1; fi
  python3 -I $F/hash/chain.py $M/$n.c $M/$n.ch.c || exit 1; cc $M/t/$n/lmx $M/$n.c; cc $M/t/$n/ch/lmx $M/$n.ch.c
  mkdir -p $M/o/$n; printf '%s: ' $n; $M/t/$n/ch/lmx $M/c/recipe.lm2 $M/c $M/c/program.lm2 $M/o/$n 2>&1 >/dev/null | grep -a "^chain"
done
for r in $(seq 1 15); do for t in $M/t/*; do n=$(basename $t); /usr/bin/time -f "%U %S" -a -o $M/$n.s $t/lmx $M/c/recipe.lm2 $M/c $M/c/program.lm2 $M/o/$n >/dev/null 2>>$M/err || echo "$n failed"; done; done
for t in $M/t/*; do n=$(basename $t); paste -d' ' $M/vold.s $M/$n.s | awk -v n=$n '{r=($3+$4)/($1+$2); a+=r; if (r<1) w++} END {printf "%s: mean new/old %.3f, faster in %d of %d\n", n, a/NR, w, NR}'; done
uptime; rm -rf "${M:?}"
