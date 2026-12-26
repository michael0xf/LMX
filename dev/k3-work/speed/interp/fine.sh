# the start of the tool in /home/mtk/k3-tool (a two-line program): own samples by function under the Reader and under the Builder
I=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/interp; M=/tmp/k3-speed-fine; G=/home/mtk/k3-tool; ulimit -s 524288
T=/home/mtk/.local/opt/lmx-tcc-jammy/root; CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
rm -rf "${M:?}"; mkdir -p $M/c $M/o; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/; $CC -g -o $M/lmx $M/lmx.c $A || exit 1
printf '%s\n' 'recipe:' '    product: "lmx.c"' '    checks:' > $M/c/recipe.lm2; printf '%s\n' 'Box:' '    a :int 1' 'Box\a := 2' > $M/c/program.lm2
head -1 $G/COMMIT
cat > $M/fine.py <<'PY'
import os, sys, collections
here = sys.argv.pop(1)
exec(open(here + "/start.py").read().split("part, own, pair, names, n =")[0].replace("here = os.path.dirname(os.path.abspath(__file__))", "here = %r" % here))
part, own, up, n = collections.Counter(), collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter), 0
for leaf, chain in zip(every, chains):
    f = [named(a) for a in [leaf] + chain]
    if not any(x.startswith("Stub_program_to_ref") or x.startswith("Stub_load") for x in f): continue
    n += 1
    k = "Reader" if any(x.startswith("Reader_") for x in f) else "Builder" if any(x.startswith("Builder_") for x in f) else "rest"
    part[k] += 1; own[k][f[0]] += 1
    up[k][(f[0], f[1] if len(f) > 1 else "")] += 1
print("start samples", n, "of", len(every))
for k, c in part.most_common():
    print("%5.1f%% %s" % (100 * c / n, k))
    for (fn, a), v in up[k].most_common(14): print("      %4.1f%% %s < %s" % (100 * v / n, fn[:55], a[:55]))
PY
python3 -I $M/fine.py $I 60 $M/lmx $M/c/recipe.lm2 $M/c $M/c/program.lm2 $M/o; rm -rf "${M:?}"; uptime
