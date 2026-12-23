#!/bin/sh
# translate_askers.sh (speed, 23 December 2026), in WSL:  sh translate_askers.sh TOOL_FOLDER KERNEL3 TARGET...
# Who calls the TARGET methods (names of the C without their hash) in one translation of KERNEL3 by the tool, two levels up.
set -u
T=${1:?}
K=${2:?}
shift 2
HERE=$(cd "$(dirname "$0")" && pwd)
W=$(mktemp -d /tmp/k3-calls.XXXXXX) || exit 2
trap 'rm -rf "$W"' EXIT
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
export PYTHONDONTWRITEBYTECODE=1
NAMES=""
for f in "$@"; do NAMES="$NAMES $(grep -oE "l_${f}_[0-9a-f]{16}" "$T/lmx.c" | head -1)"; done
python3 "$HERE/../helper/sampler/instrument_edges.py" "$T/lmx.c" "$W/e.c" $NAMES > /dev/null || exit 2
"$TCC" -B"$LIB" -D_GNU_SOURCE -pthread -o "$W/e" "$W/e.c" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2> /dev/null || exit 2
cp "$T/lmx.lmx" "$W/e.lmx" && mkdir "$W/out" || exit 2
ulimit -s 524288
CT_EDGES="$W/edges" "$W/e" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$W/out" > /dev/null 2>&1 || { echo "the translation failed" >&2; exit 2; }
python3 - "$W/edges" $NAMES <<'PY'
import collections, re, sys
def short(n): return re.sub(r"_[0-9a-f]{16}$", "", n)[2:]
by = collections.defaultdict(list)
for l in open(sys.argv[1]).read().split("\n"):
    p = l.split()
    if len(p) == 3: by[p[1]].append((int(p[2]), p[0]))
for t in sys.argv[2:]:
    got = sorted(by[t], reverse=True)
    print("== %s: %d" % (short(t), sum(c for c, _ in got)))
    for c, f in got[:10]:
        print("   %9d %s" % (c, short(f)[:80]))
PY
