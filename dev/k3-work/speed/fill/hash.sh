F=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/fill; M=/tmp/k3-speed-hash; G=/home/mtk/k3-tool; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/c $M/t; head -1 $G/COMMIT
printf '%s\n' 'recipe:' '    product: "lmx.c"' '    checks:' > $M/c/recipe.lm2
printf '%s\n' 'include: "<stdio.h>"' 'Fib:' '    n :int 0' '    return: int' '    run:' '        if: n < 2' '            return: n' '        return: Fib\run(n - 1) + Fib\run(n - 2)' 'c.printf("%d\n" Fib\run(20))' > $M/c/program.lm2
build() { mkdir -p $M/t/$1; cp $G/lmx.lmx $G/lmx.build $M/t/$1/; cp $2 $M/t/$1/lmx.c; /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/t/$1/lmx $2 -latomic -lm || exit 1; cp $G/lmx.c $M/t/$1/lmx.c; }
build old $G/lmx.c
grep -n "2654435761" $G/lmx.c | head -5
for v in "6 2 4" "7 2 5" "6 3 3"; do n=v$(echo $v | tr -d ' '); python3 -I $F/hash.py $G/lmx.c $M/$n.c $v || exit 1; build $n $M/$n.c; done
for r in $(seq 1 25); do for t in $M/t/*; do n=$(basename $t); mkdir -p $M/o/$n; /usr/bin/time -f "$n %U %S %e" -a -o $M/times $t/lmx $M/c/recipe.lm2 $M/c $M/c/program.lm2 $M/o/$n >/dev/null 2>>$M/err || echo "$n failed"; done; done
for n in $(ls $M/t); do cmp $M/o/old/lmx.c $M/o/$n/lmx.c && cmp $M/o/old/lmx.lmx $M/o/$n/lmx.lmx && echo "$n same product"; awk -v n=$n '$1==n {print $2+$3}' $M/times | sort -n | awk -v n=$n '{a[NR]=$1} END {printf "%s cpu seconds: min %.2f median %.2f max %.2f\n", n, a[1], a[int((NR+1)/2)], a[NR]}'; done
for n in $(ls $M/t); do awk -v n=$n '$1==n {print $2+$3}' $M/times > $M/$n.s; done; for n in $(ls $M/t); do paste $M/old.s $M/$n.s | awk -v n=$n '{r=$2/$1; a+=r; if ($2<$1) w++} END {printf "%s pairs: mean new/old %.3f, faster in %d of %d\n", n, a/NR, w, NR}'; done
uptime; rm -rf "${M:?}"
