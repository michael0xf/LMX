#!/bin/sh
# two_tools_who.sh (speed, 23 December 2026), in WSL, after two_tools.sh RUN:  sh two_tools_who.sh RUN
# Samples of -g builds of the two tools' own C, side by side by method; and who calls the grown methods.
set -u
RUN=${1:?}
HERE=$(cd "$(dirname "$0")" && pwd)
W=/tmp/k3-speed-$RUN
K=/tmp/k3-cmp/kernel/lmx-dev/kernel-3
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export PYTHONDONTWRITEBYTECODE=1
ulimit -s 524288
for t in A C; do
    "$TCC" -B"$LIB" -D_GNU_SOURCE -g -pthread -o "$W/$t/g" "$W/$t.c" "$ATOMIC" || exit 2
    cp "$W/$t.lmx" "$W/$t/g.lmx"; mkdir -p "$W/$t/out3"
    LD_PRELOAD="$W/libdeep.so" SAMPLER_OUT="$W/$t.g.bin" "$W/$t/g" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$W/$t/out3" > /dev/null 2>&1
    echo "$t sampled: exit $?"
    T=""
    for f in Types_arena_to_ref_lmx_written_decimal Admission_arena_value_number Graph_cell_asked_fill Records_value_type_of Printer_arena_place_field Types_value_to_ref_lmx_family; do
        n=$(grep -oE "l_${f}_[0-9a-f]{16}" "$W/$t.c" | head -1); T="$T $n"
    done
    python3 "$HERE/../helper/sampler/instrument_edges.py" "$W/$t.c" "$W/$t.e.c" $T > /dev/null || exit 2
    "$TCC" -B"$LIB" -D_GNU_SOURCE -pthread -o "$W/$t/e" "$W/$t.e.c" "$ATOMIC" || exit 2
    cp "$W/$t.lmx" "$W/$t/e.lmx"; mkdir -p "$W/$t/out4"
    CT_EDGES="$W/$t.edges" "$W/$t/e" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$W/$t/out4" > /dev/null 2>&1
    echo "$t edges: exit $?"
done
python3 - "$HERE" "$W" <<'PY'
import collections, re, sys
sys.path.insert(0, sys.argv[1])
from report import load
W = sys.argv[2]
res = {}
for t in "AC":
    recs = load("%s/%s/g" % (W, t), "%s/%s.g.bin" % (W, t))
    self_, incl = collections.Counter(), collections.Counter()
    for inner, outer in recs:
        chain = [x for x in inner if x]
        if chain: self_[chain[0]] += 1
        for n in set(chain) | set(x for x in outer if x): incl[n] += 1
    res[t] = (len(recs), self_, incl)
a, c = res["A"], res["C"]
print("samples: A %d, C %d" % (a[0], c[0]))
for title, i, top in (("inclusive", 2, 34), ("self", 1, 16)):
    print("-- %s, per thousand of its own tool's samples scaled to samples: grown A -> C" % title)
    for n in sorted(set(a[i]) | set(c[i]), key=lambda n: -(c[i][n] - a[i][n]))[:top]:
        print("   %6d -> %6d  %s" % (a[i][n], c[i][n], n[:80]))
def short(n):
    n = re.sub(r"_[0-9a-f]{16}$", "", n); return n[2:] if n.startswith("l_") else n
for t in "AC":
    rows = [l.split() for l in open("%s/%s.edges" % (W, t)).read().split("\n") if len(l.split()) == 3]
    by = collections.defaultdict(list)
    for f, x, k in rows: by[short(x)].append((int(k), short(f)))
    for x in by:
        print("== %s who calls %s (%d): %s" % (t, x[:50], sum(k for k, _ in by[x]), "; ".join("%s %d" % (f[:56], k) for k, f in sorted(by[x], reverse=True)[:6])))
PY
