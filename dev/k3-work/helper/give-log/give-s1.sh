#!/bin/sh
# give-s1.sh (helper, 29 December 2026; sonnet's check of the stale read by the ranges given back). The tool of sonnet's S1 (his b/3, his tree) is made with
# give_log.py (one GIVE line per chunk give) and built by TinyCC with the tool's own switches; sonnet's reproduction runs twice (no switch); each run is
# checked by check_give.py: the printed numbers of the lm_e6 line, and the numbers minus one, against the ranges given back in that same run. Results in
# $W/summary.txt. Through room_wsl_q.sh.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
G=$REPO/dev/k3-work/helper/give-log
KT=/tmp/k3-tree-sonnet-s232s
B=/tmp/k3-coder-fast-sonnets232r/generations/b/3
W=/tmp/k3-helper-give
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
K=$KT/lmx-dev/kernel-3
SUM=$W/summary.txt

rm -rf "$W"
mkdir -p "$W/g" || exit 2
cp "$B/lmx.c" "$B/lmx.build" "$B/lmx.lmx" "$W/g/" || exit 2
echo "tool: $B with give_log.py" > "$SUM"
python3 -I "$G/give_log.py" "$W/g/lmx.c" "$W/g/lmx-g.c" >> "$SUM" 2>&1 || { echo "== give_log failed" >> "$SUM"; exit 2; }

cd "$KT" || exit 2
HERE=$KT/tools/lmx_dev
CHECKOUT=$KT
TAB=$(printf '\t')
export HERE CHECKOUT TAB ATOMIC
. tools/lmx_dev/target_row.sh
lmx_target "$W/g/lmx.build" "$ATOMIC" || { echo "== lmx_target failed" >> "$SUM"; exit 2; }
( ulimit -v $((1212 * 1024)) && exec "$TCC" -B"$TCC_LIBDIR" -g $CFLAGS -o "$W/g/lmx" "$W/g/lmx-g.c" $LIBS ) > "$W/g/build.out" 2>&1
echo "TinyCC build: exit $?" >> "$SUM"
[ -x "$W/g/lmx" ] || { tail -n 4 "$W/g/build.out" >> "$SUM"; echo "== no binary" >> "$SUM"; exit 2; }

for r in 1 2; do
    X=$W/run$r
    rm -rf "$X"
    mkdir -p "$X/bin" "$X/out" || exit 2
    cp "$W/g/lmx" "$X/bin/lmx" && cp "$B/lmx.lmx" "$X/bin/lmx.lmx" || exit 2
    ( cd "$X/out" && ulimit -s 524288 && timeout 1800 ../bin/lmx "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$PWD" > "$X/run.out" 2> "$X/run.err" )
    echo "run$r: exit $?" >> "$SUM"
    python3 -I "$G/check_give.py" "$X/run.err" "$X/out/lmx.c" >> "$SUM" 2>&1
done
echo "== give s1 done" >> "$SUM"
cat "$SUM"
