#!/bin/sh
# two_tools.sh (speed, 23 December 2026), in WSL:  sh two_tools.sh RUN
# The tools A and C of /tmp/k3-cmp on the SAME tree /tmp/k3-cmp/kernel: sampled (deep.c) and then counted (every function of each
# tool's own C, which is its translation of its own kernel), set side by side by method. A measurement only; haiku's folders are read.
set -u
ulimit -s 524288
RUN=${1:?}
CT=${2:-/tmp/k3-cmp/C}
CS=${3:-/home/mtk/k3-tool}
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
    LD_PRELOAD="$W/libdeep.so" SAMPLER_OUT="$W/$t.bin" "$([ $t = C ] && echo $CT || echo /tmp/k3-cmp/A)/lmx" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$W/$t/out" > "$W/$t.log" 2>&1
    echo "$t sampled: exit $?"
done
# A's own C is what A writes for this tree (the fixed point); C's own C is the shared tool's (88cadc805)
cp "$W/A/out/lmx.c" "$W/A.c" && cp "$W/A/out/lmx.lmx" "$W/A.lmx" && cp "$CS/lmx.c" "$W/C.c" && cp "$CS/lmx.lmx" "$W/C.lmx" || exit 2
for t in A C; do
    python3 "$HERE/../helper/sampler/instrument_counts.py" "$W/$t.c" "$W/$t.counted.c" > /dev/null || exit 2
    "$TCC" -B"$LIB" -D_GNU_SOURCE -pthread -o "$W/$t/counted" "$W/$t.counted.c" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2> /dev/null || exit 2
    cp "$W/$t.lmx" "$W/$t/counted.lmx"
    mkdir -p "$W/$t/out2"
    CT_OUT="$W/$t.counts" "$W/$t/counted" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$W/$t/out2" > "$W/$t.count.log" 2>&1
    echo "$t counted: exit $?; the same C as sampled: $(cmp -s "$W/$t/out/lmx.c" "$W/$t/out2/lmx.c" && echo yes || echo NO)"
done
python3 - "$HERE" "$W" <<'PY'
import re, sys
W = sys.argv[2]
def counts(t):
    out = {}
    for line in open("%s/%s.counts" % (W, t)).read().split("\n")[1:]:
        p = line.split()
        if len(p) == 2:
            n = re.sub(r"_[0-9a-f]{16}$", "", p[1]); n = n[2:] if n.startswith("l_") else n
            out[n[:80]] = out.get(n[:80], 0) + int(p[0])
    return out
a, c = counts("A"), counts("C")
print("-- calls: the most added (A -> C)")
for n in sorted(set(a) | set(c), key=lambda n: -(c.get(n, 0) - a.get(n, 0)))[:16]:
    print("   %10d -> %10d  %s" % (a.get(n, 0), c.get(n, 0), n))
PY
