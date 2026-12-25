# where the time of a turn goes: share of samples by function (own and with what is under it) beside the calls per turn; 216, main's tool
I=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/interp; M=/tmp/k3-speed-turn/nwe; T=/home/mtk/.local/opt/lmx-tcc-jammy/root; CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; ulimit -s 524288
D=$M/base-1000010/o; $CC -g -o $D/g $D/lmx.c $A -lm >$D/gcc 2>&1 && cp $D/lmx.lmx $D/g.lmx && cd $M/tree && python3 -I $I/first.py 60 $D/g > $D/prof.txt 2>&1
python3 -I - $D/prof.txt $M/base-10/calls $M/base-1010/calls <<'PY'
import sys, re
def load(p):
    d = {}
    for l in open(p):
        n, k = l.split(); d[k] = d.get(k, 0) + int(n)
    return d
a, b = load(sys.argv[2]), load(sys.argv[3])
per = {k: (b[k] - a.get(k, 0)) / 1000.0 for k in b}
text = open(sys.argv[1]).read().split("\n")
sec = None; own, under = {}, {}
for l in text:
    if l.startswith("-- "): sec = l[3:]; continue
    m = re.match(r"\s*([0-9.]+)% (\S+)$", l)
    if m and sec == "own": own[m[2]] = float(m[1])
    if m and sec == "under": under[m[2]] = float(m[1])
print(text[0])
print("own%  calls/turn  function")
for k, v in sorted(own.items(), key=lambda x: -x[1]):
    hit = [c for n, c in per.items() if n.startswith(k[:40]) or k.startswith(n[:40])]
    print("%5.1f %9.0f  %s" % (v, hit[0] if hit else -1, k))
print("-- under"); [print("%5.1f %s" % (v, k)) for k, v in list(under.items())[:30]]
al = {k: c for k, c in per.items() if c >= 0.5 and re.search(r"allocate|_free$|address_free", k)}
print("-- allocations and frees per turn"); [print("%6.0f %s" % (c, k)) for k, c in sorted(al.items(), key=lambda x: -x[1])]
PY
