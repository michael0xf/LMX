#!/bin/sh
# start_askers.sh (speed, 23 December 2026), in WSL:  sh start_askers.sh RUN TOOL_FOLDER TARGET...
# Who calls the TARGET methods (names of the C without their hash) in the start of the tool of TOOL_FOLDER alone, two levels.
set -u
RUN=${1:?}
FROM=${2:?}
shift 2
HERE=$(cd "$(dirname "$0")" && pwd)
W=/tmp/k3-speed-$RUN
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
export PYTHONDONTWRITEBYTECODE=1
rm -rf "$W" && mkdir -p "$W" || exit 2
cp "$FROM/lmx.c" "$W/" && cp "$FROM/lmx.lmx" "$W/e.lmx" || exit 2
T=""
for f in "$@"; do
    T="$T $(grep -oE "l_${f}_[0-9a-f]{16}" "$W/lmx.c" | head -1)"
done
python3 "$HERE/../helper/sampler/instrument_edges.py" "$W/lmx.c" "$W/e.c" $T > /dev/null || exit 2
"$TCC" -B"$LIB" -pthread -o "$W/e" "$W/e.c" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2> /dev/null || exit 2
CT_EDGES="$W/edges.txt" "$W/e" > /dev/null 2>&1
python3 - "$W/edges.txt" $T <<'PY'
import collections, re, sys
def short(n): return re.sub(r"_[0-9a-f]{16}$", "", n)[2:]
rows = [l.split() for l in open(sys.argv[1]).read().split("\n") if len(l.split()) == 3]
by = collections.defaultdict(list)
for f, x, c in rows:
    by[x].append((int(c), f))
for t in sys.argv[2:]:
    got = sorted(by[t], reverse=True)
    print("== %s: %d" % (short(t), sum(c for c, _ in got)))
    for c, f in got[:8]:
        up = sorted(by.get(f, []), reverse=True)[:3]
        print("   %9d %s   <- %s" % (c, short(f)[:58], "; ".join("%s %d" % (short(g)[:44], k) for k, g in up)))
PY
