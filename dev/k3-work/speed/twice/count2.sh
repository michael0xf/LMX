# the calls of every method, t225d against t226, over opus' program (the whole kernel walked); gcc -O1 with hooks, both at once
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/twice; M=/tmp/k3-speed-tw; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M/src
cp $R/dev/k3-work/astra-web/books/s2499/04a.lm2 $M/src/program.lm2; printf '\nProbe\\run()\n' >> $M/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $M/src/recipe.lm2
/usr/bin/gcc -O1 -w -c $D/hook.c -o $M/hook.o || exit 1
one() { k=$1; mkdir -p $M/$k/tool $M/$k/out; cp /tmp/k3-opus-t$k/lmx.c /tmp/k3-opus-t$k/lmx.lmx /tmp/k3-opus-t$k/lmx.build $M/$k/tool/
  timeout 900 /usr/bin/gcc -O1 -fno-inline -no-pie -w -finstrument-functions -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/tool/lmx $M/$k/tool/lmx.c -x none $M/hook.o -latomic -lm || return 1
  ( cd $M/$k/out && timeout 1500 $M/$k/tool/lmx $M/src/recipe.lm2 $M/src $M/src/program.lm2 $M/$k/out >run.out 2>run.err ); echo "$k exit $?"; grep -a "every method" $M/$k/out/run.out | head -2
  nm -n $M/$k/tool/lmx | awk '$2 ~ /[tT]/ {print $1, $3}' > $M/$k.nm; grep -a "^call " $M/$k/out/run.err | while read x a c; do echo "$a $c"; done > $M/$k.raw
  python3 -I $R/dev/k3-work/speed/growth225/names.py $M/$k.nm $M/$k.raw > $M/$k.tsv; }
one 225d & one 226 & wait
python3 -I - $M/225d.tsv $M/226.tsv <<'PY'
import sys, collections
def rd(p):
    c=collections.Counter()
    for l in open(p):
        n,v=l.split(); c[n]+=int(v)
    return c
a,b=rd(sys.argv[1]),rd(sys.argv[2])
print("calls total %.1f M -> %.1f M" % (sum(a.values())/1e6, sum(b.values())/1e6))
print("== rarely called methods whose count grew by 1.8 times or more (the walk's roots)")
for n in sorted(set(a)|set(b), key=lambda n: (b[n], n)):
    if b[n] <= 3000 and b[n] >= 1.8*max(a[n],0.5) and b[n]>=2: print("   %s  %d -> %d" % (n[:80], a[n], b[n]))
print("== largest growth of calls")
for d,n in sorted(((b[n]-a[n],n) for n in set(a)|set(b)), reverse=True)[:8]: print("   +%.1f M  %.1f -> %.1f  %s" % (d/1e6, a[n]/1e6, b[n]/1e6, n[:80]))
PY
cp $M/225d.tsv $M/226.tsv /tmp/k3-speed-tw-keep/; rm -rf "${M:?}"
