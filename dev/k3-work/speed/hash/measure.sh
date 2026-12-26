# old (223, the shared tool) against new (the hash), gcc -O1 both: the walks of the table on alike names and on the kernel's self-translation, and the processor time of both
F=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/hash; M=/tmp/k3-speed-hm; G=/home/mtk/k3-tool; B=/tmp/k3-coder-fast-speed-hash/generations/b/3; T=/tmp/k3-speed-hash-tree; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/old $M/new $M/c
cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/old/; cp $B/lmx.c $B/lmx.lmx $B/lmx.build $M/new/
for k in old new; do
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/lmx $M/$k/lmx.c -latomic -lm || exit 1
  python3 -I $F/chain.py $M/$k/lmx.c $M/$k/chain.c || exit 1
  mkdir $M/$k/ch; cp $M/$k/lmx.c $M/$k/lmx.lmx $M/$k/lmx.build $M/$k/ch/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/ch/lmx $M/$k/chain.c -latomic -lm || exit 1
done
printf '%s\n' 'recipe:' '    product: "lmx.c"' '    checks:' > $M/c/recipe.lm2
python3 -I - $M/c/program.lm2 <<'PY'
import sys
n = 3000
out = ['include: "<stdio.h>"'] + ["x%d :int %d" % (i, i) for i in range(n)] + ["field_%03d :int %d" % (i, i) for i in range(1000)] + ['%s :int 1' % c for c in "abcdefgh"]
out += ['c.printf("%%d\\n" x1 + x%d)' % (n - 1)]
open(sys.argv[1], "w").write("\n".join(out) + "\n")
PY
for k in old new; do mkdir -p $M/o/$k; echo "== $k alike names"; $M/$k/ch/lmx $M/c/recipe.lm2 $M/c $M/c/program.lm2 $M/o/$k >/dev/null 2>$M/err; echo "exit $?"; grep -a "^chain" $M/err; done
cmp $M/o/old/lmx.c $M/o/new/lmx.c && echo "alike names: the same C"
ls /tmp/k3-coder-fast-speed-hash/generations/ ; grep -m5 -E "lmx .*recipe|recipe.lm2" /tmp/k3-coder-fast-speed-hash/log | cut -c1-300
# the self-translation: both tools translate the same sources (the new tree's)
S=$T/lmx-dev/kernel-3
for k in old new; do mkdir -p $M/self-ch/$k; ( cd $M/self-ch/$k && $M/$k/ch/lmx $S/recipe.lm2 $S $S/tool-program.lm2 $M/self-ch/$k >run.out 2>run.err ); echo "== $k self-translation, walks: exit $?"; grep -a "^chain" $M/self-ch/$k/run.err; done
for r in 1 2 3 4 5; do for k in old new; do mkdir -p $M/self/$k; ( cd $M/self/$k && /usr/bin/time -f "$k %U %S" -a -o $M/times $M/$k/lmx $S/recipe.lm2 $S $S/tool-program.lm2 $M/self/$k >run.out 2>run.err ) || echo "$k failed"; done; done
cmp $M/self/old/lmx.c $M/self/new/lmx.c && cmp $M/self/old/lmx.lmx $M/self/new/lmx.lmx && echo "self-translation: the same product"
for k in old new; do awk -v n=$k '$1==n {print $2+$3}' $M/times | sort -n | awk -v n=$k '{a[NR]=$1} END {printf "%s self-translation cpu seconds: min %.2f median %.2f max %.2f\n", n, a[1], a[3], a[NR]}'; done
uptime; rm -rf "${M:?}"
