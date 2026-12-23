#!/bin/sh
# reader_counts.sh (speed, 23 December 2026), in WSL:  sh reader_counts.sh RUN
# The start of the shared tool alone (no launch values: it reads lmx.lmx beside it and exits 2), counted: every function's calls
# (helper's instrument_counts.py), the same on the text without its comment lines, and who calls the heavy ones
# (instrument_edges.py). Counts only; needs no quiet machine.
set -u
RUN=${1:?}
HERE=$(cd "$(dirname "$0")" && pwd)
W=/tmp/k3-speed-$RUN
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export PYTHONDONTWRITEBYTECODE=1
rm -rf "$W" && mkdir -p "$W" || exit 2
cp /home/mtk/k3-tool/lmx.c /home/mtk/k3-tool/lmx.lmx "$W/" || exit 2
echo "tool commit $(cat /home/mtk/k3-tool/COMMIT)"
python3 "$HERE/../helper/sampler/instrument_counts.py" "$W/lmx.c" "$W/c.c" > /dev/null || exit 2
"$TCC" -B"$LIB" -pthread -o "$W/whole" "$W/c.c" "$ATOMIC" 2> /dev/null || exit 2
cp "$W/whole" "$W/bare" && cp "$W/lmx.lmx" "$W/whole.lmx" && grep -v '^[[:space:]]*#' "$W/lmx.lmx" > "$W/bare.lmx"
CT_OUT="$W/whole.counts" "$W/whole" > /dev/null 2>&1; echo "whole: exit $?"
CT_OUT="$W/bare.counts" "$W/bare" > /dev/null 2>&1; echo "without comment lines: exit $?"
T=""
for f in Names_arena_bytes_count_intern Text_value_is_sign Text_value_is_word_byte Operations_list_name_to_ref_sign_row \
         Arena_arena_count_alignment_allocate Memory_left_right_count_compare; do
    n=$(grep -oE "l_${f}_[0-9a-f]{16}" "$W/lmx.c" | head -1)
    T="$T $n"
done
python3 "$HERE/../helper/sampler/instrument_edges.py" "$W/lmx.c" "$W/e.c" $T > /dev/null || exit 2
"$TCC" -B"$LIB" -pthread -o "$W/edges" "$W/e.c" "$ATOMIC" 2> /dev/null || exit 2
cp "$W/lmx.lmx" "$W/edges.lmx"
CT_EDGES="$W/edges.txt" "$W/edges" > /dev/null 2>&1
python3 - "$W" $T <<'PY'
import re, sys
W, targets = sys.argv[1], sys.argv[2:]
def short(n): return re.sub(r"_[0-9a-f]{16}$", "", n)[2:] if n.startswith("l_") else n
def counts(p):
    return {short(l.split()[1]): int(l.split()[0]) for l in open(p).read().split("\n")[1:] if len(l.split()) == 2}
a, b = counts(W + "/whole.counts"), counts(W + "/bare.counts")
t = open(W + "/lmx.lmx", "rb").read(); u = open(W + "/bare.lmx", "rb").read()
print("text %d bytes, %d lines; without comment lines %d bytes, %d lines" % (len(t), t.count(10), len(u), u.count(10)))
print("-- calls: whole / without comments")
for k, v in sorted(a.items(), key=lambda kv: -kv[1])[:45]:
    print("%10d %10d %s" % (v, b.get(k, 0), k[:60]))
rows = [l.split() for l in open(W + "/edges.txt").read().split("\n") if len(l.split()) == 3]
for tg in targets:
    got = sorted([(int(c), f) for f, x, c in rows if x == tg], reverse=True)[:6]
    print("== who calls %s: %s" % (short(tg), "; ".join("%s %d" % (short(f)[:55], c) for c, f in got)))
PY
