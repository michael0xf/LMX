# self.sh FOLDER_A FOLDER_B: the start of both under callgrind, the difference of each method's OWN instructions and of its calls; keeps the callgrind files in /tmp/k3-speed-self
W=/tmp/k3-speed-self; rm -rf "${W:?}"; ulimit -s 524288
i=0; for G in "$1" "$2"; do i=$((i+1)); mkdir -p $W/$i; cp $G/lmx.c $G/lmx.build $W/$i/; [ -f $G/lmx.lmx ] && cp $G/lmx.lmx $W/$i/
  /usr/bin/gcc -O1 -g -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/$i/lmx $W/$i/lmx.c -latomic -lm || exit 1
  (cd $W/$i && valgrind --tool=callgrind --compress-strings=no --callgrind-out-file=cg ./lmx >/dev/null 2>&1); done
python3 -I - $W <<'PY'
import sys, re, collections
W = sys.argv[1]
def short(n): return re.sub(r"_[0-9a-f]{16}", "", n)
def load(i):
    own = collections.Counter(); calls = collections.Counter(); fn = None; cfn = None; skip = False
    for l in open("%s/%s/cg" % (W, i)):
        if l.startswith("fn="): fn = short(l[3:].strip())
        elif l.startswith("cfn="): cfn = short(l[4:].strip())
        elif l.startswith("calls="): calls[(fn, cfn)] += int(l[6:].split()[0]); skip = True
        elif l[:1].isdigit() or l[:1] in "+-*":
            if skip: skip = False; continue
            p = l.split()
            if len(p) > 1: own[fn] += int(p[1])
    return own, calls
(a, ca), (b, cb) = load(1), load(2)
print("own total, G: %.3f -> %.3f" % (sum(a.values()) / 1e9, sum(b.values()) / 1e9))
for n in sorted(set(a) | set(b), key=lambda n: -abs(b[n] - a[n]))[:14]: print("%+8.1f M (%.1f -> %.1f) %s" % ((b[n] - a[n]) / 1e6, a[n] / 1e6, b[n] / 1e6, n[:80]))
print("calls that changed most:")
for k in sorted(set(ca) | set(cb), key=lambda k: -abs(cb[k] - ca[k]))[:16]: print("%+10d (%d -> %d) %s -> %s" % (cb[k] - ca[k], ca[k], cb[k], (k[0] or "")[:45], (k[1] or "")[:45]))
PY
