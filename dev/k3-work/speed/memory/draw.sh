# the bytes one declaration takes: translation of programs with 1000 and 2000 lines of one form, live at exit (releases are frozen after the start), Reader and Builder askers only; the difference / 1000
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/memory; W=/tmp/k3-speed-draw; ulimit -s 524288; rm -rf "${W:?}"; mkdir -p $W/t; G=/tmp/k3-coder-fast-j231b/generations/b/3
cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/t/; python3 -I $D/patch.py $W/t/lmx.c || exit 1
/usr/bin/gcc -O1 -g -fno-omit-frame-pointer -fno-optimize-sibling-calls -no-pie -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/t/lmx $W/t/lmx.c $D/live.c -latomic -lm || exit 1
for form in decl struct; do for n in 1000 2000; do d=$W/$form$n; mkdir -p $d/src $d/out; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $d/src/recipe.lm2
  python3 -I -c "
import sys
n=int(sys.argv[1]); f=sys.argv[2]
L=['x%04d :int 5'%i if f=='decl' else 'S%04d: a :int 1, b :int 2'%i for i in range(n)]
open(sys.argv[3],'w').write('Main:\n    return: int\n    run:\n        return: 0\n'+'\n'.join(L)+'\nMain\\\\run()\n')" $n $form $d/src/program.lm2
  ( cd $d/out && $W/t/lmx $d/src/recipe.lm2 $d/src $d/src/program.lm2 . >run.out 2>&1; echo "$form $n exit $?" ); done; done
python3 -I - $W <<'PY'
import sys, subprocess, collections, re, glob
W = sys.argv[1]
def load(d):
    rows = [l.split("\t") for l in open(d + "/out/live.tsv").read().split("\n") if l]
    addrs = sorted({a for r in rows for a in r[3:6] if a != "(nil)"})
    out = subprocess.run(["addr2line", "-f", "-e", W + "/t/lmx"] + addrs, capture_output=True, text=True).stdout.split("\n")
    name = {a: re.sub(r"_[0-9a-f]{16}$", "", out[2 * i])[2:] for i, a in enumerate(addrs)}; name["(nil)"] = ""
    n = collections.Counter(); b = collections.Counter()
    for r in rows:
        ch = [name[a] for a in r[3:6]]
        k = " < ".join(x for x in ch if x and not x.startswith("Arena_arena_count"))
        n[k] += int(r[0]); b[k] += int(r[1])
    return n, b
for form in ("decl", "struct"):
    na, ba = load("%s/%s1000" % (W, form)); nb, bb = load("%s/%s2000" % (W, form))
    ks = sorted(set(nb) | set(na), key=lambda k: -(bb[k] - ba[k]))
    print("== one %s line: %.0f bytes in %.2f allocations" % (form, (sum(bb.values()) - sum(ba.values())) / 1000, (sum(nb.values()) - sum(na.values())) / 1000))
    for k in ks[:14]:
        if bb[k] - ba[k] > 500: print("%7.1f B %6.2f  %s" % ((bb[k] - ba[k]) / 1000, (nb[k] - na[k]) / 1000, k[:150]))
PY
rm -rf $W
