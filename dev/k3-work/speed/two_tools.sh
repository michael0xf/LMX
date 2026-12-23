#!/bin/sh
# two_tools.sh (speed, 23 December 2026), in WSL:  sh two_tools.sh RUN
# The tools A and C of /tmp/k3-cmp on the SAME tree /tmp/k3-cmp/kernel: sampled (deep.c) and then counted (every function of each
# tool's own C, which is its translation of its own kernel), set side by side by method. A measurement only; haiku's folders are read.
set -u
ulimit -s 524288
RUN=${1:?}
HERE=$(cd "$(dirname "$0")" && pwd)
W=/tmp/k3-speed-$RUN
K=/tmp/k3-cmp/kernel/lmx-dev/kernel-3
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
export PYTHONDONTWRITEBYTECODE=1
rm -rf "$W" && mkdir -p "$W" || exit 2
"$TCC" -B"$LIB" -shared -o "$W/libdeep.so" "$HERE/deep.c" || exit 2
for t in A C; do
    mkdir -p "$W/$t/out"
    LD_PRELOAD="$W/libdeep.so" SAMPLER_OUT="$W/$t.bin" /tmp/k3-cmp/$t/lmx "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$W/$t/out" > "$W/$t.log" 2>&1
    echo "$t sampled: exit $?"
done
# A's own C is what A writes for this tree (the fixed point); C's own C is the shared tool's (88cadc805)
cp "$W/A/out/lmx.c" "$W/A.c" && cp "$W/A/out/lmx.lmx" "$W/A.lmx" && cp /home/mtk/k3-tool/lmx.c "$W/C.c" && cp /home/mtk/k3-tool/lmx.lmx "$W/C.lmx" || exit 2
for t in A C; do
    python3 "$HERE/../helper/sampler/instrument_counts.py" "$W/$t.c" "$W/$t.counted.c" > /dev/null || exit 2
    "$TCC" -B"$LIB" -D_GNU_SOURCE -pthread -o "$W/$t/counted" "$W/$t.counted.c" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2> /dev/null || exit 2
    cp "$W/$t.lmx" "$W/$t/counted.lmx"
    mkdir -p "$W/$t/out2"
    CT_OUT="$W/$t.counts" "$W/$t/counted" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$W/$t/out2" > "$W/$t.count.log" 2>&1
    echo "$t counted: exit $?; the same C as sampled: $(cmp -s "$W/$t/out/lmx.c" "$W/$t/out2/lmx.c" && echo yes || echo NO)"
done
python3 - "$HERE" "$W" <<'PY'
import collections, re, sys
sys.path.insert(0, sys.argv[1])
from report import load
W = sys.argv[2]
def stats(t):
    recs = load("/tmp/k3-cmp/%s/lmx" % t, "%s/%s.bin" % (W, t))
    self_, incl = collections.Counter(), collections.Counter()
    for inner, outer in recs:
        chain = [x for x in inner if x]
        if chain: self_[chain[0]] += 1
        for n in set(chain) | set(x for x in outer if x): incl[n] += 1
    counts = {}
    for line in open("%s/%s.counts" % (W, t)).read().split("\n")[1:]:
        p = line.split()
        if len(p) == 2:
            n = re.sub(r"_[0-9a-f]{16}$", "", p[1]); n = n[2:] if n.startswith("l_") else n
            counts[n[:80]] = counts.get(n[:80], 0) + int(p[0])
    return len(recs), self_, incl, counts
a, c = stats("A"), stats("C")
print("samples (5 ms CPU each): A %d, C %d" % (a[0], c[0]))
for title, i in (("inclusive", 2), ("self", 1)):
    print("-- %s samples: grown in C (A -> C)" % title)
    names = set(a[i]) | set(c[i])
    for n in sorted(names, key=lambda n: -(c[i][n] - a[i][n]))[:30 if i == 2 else 20]:
        print("   %6d -> %6d  %s" % (a[i][n], c[i][n], n[:80]))
print("-- calls: the most added (A -> C)")
names = set(a[3]) | set(c[3])
for n in sorted(names, key=lambda n: -(c[3].get(n, 0) - a[3].get(n, 0)))[:30]:
    print("   %10d -> %10d  %s" % (a[3].get(n, 0), c[3].get(n, 0), n))
PY
