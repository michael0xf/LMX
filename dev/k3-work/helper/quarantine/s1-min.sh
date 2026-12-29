#!/bin/sh
# s1-min.sh MIN (helper, 29 December 2026; sonnet's note of the same day: the writer reads through a stale record of a chunk under 64 KiB, which malloc gave
# back; the quarantine so far held only chunks of 64 KiB and more). This is sonnet's reproduction of S1 (his tree, his b/3 tool, as in s1-control.sh), with the
# quarantine threshold MIN (4096: every chunk of a page and more has its own mapping) and LMX_QUARANTINE=1, twice. Each run: the exit code and the line
# `lm_e6[16] = ` of the output C. A signal (exit 139) at the read is the net catching it. Results in $W/summary.txt. Through room_wsl_q.sh.
set -u
MIN=${1:-4096}
REPO=/mnt/c/Nyasha_Planet/LMX
H=$REPO/dev/k3-work/helper/quarantine
KT=/tmp/k3-tree-sonnet-s232s
B=/tmp/k3-coder-fast-sonnets232r/generations/b/3
W=/tmp/k3-helper-s1min$MIN
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
K=$KT/lmx-dev/kernel-3
SUM=$W/summary.txt

rm -rf "$W"
mkdir -p "$W/q" || exit 2
cp "$B/lmx.c" "$B/lmx.build" "$B/lmx.lmx" "$W/q/" || exit 2
echo "threshold $MIN; base $B" > "$SUM"
python3 -I "$H/quarantine.py" "$W/q/lmx.c" "$W/q/lmx-q.c" >> "$SUM" 2>&1 || { echo "== quarantine transform failed" >> "$SUM"; exit 2; }
sed -i "s/^#define QUARANTINE_MIN_ 65536U\$/#define QUARANTINE_MIN_ ${MIN}U/" "$W/q/lmx-q.c"
n=$(grep -c "^#define QUARANTINE_MIN_ ${MIN}U\$" "$W/q/lmx-q.c")
echo "threshold line set: $n" >> "$SUM"
[ "$n" = 1 ] || { echo "== threshold line not set" >> "$SUM"; exit 2; }
python3 -I "$H/quarantine_pages.py" "$W/q/lmx-q.c" "$W/q/lmx-qp.c" >> "$SUM" 2>&1 || { echo "== quarantine_pages transform failed" >> "$SUM"; exit 2; }

cd "$KT" || exit 2
HERE=$KT/tools/lmx_dev
CHECKOUT=$KT
TAB=$(printf '\t')
export HERE CHECKOUT TAB ATOMIC
. tools/lmx_dev/target_row.sh
lmx_target "$W/q/lmx.build" "$ATOMIC" || { echo "== lmx_target failed" >> "$SUM"; exit 2; }
( ulimit -v $((1212 * 1024)) && exec "$TCC" -B"$TCC_LIBDIR" -g $CFLAGS -o "$W/q/lmx" "$W/q/lmx-qp.c" $LIBS ) > "$W/q/build.out" 2>&1
echo "TinyCC build: exit $?" >> "$SUM"
[ -x "$W/q/lmx" ] || { tail -n 4 "$W/q/build.out" >> "$SUM"; echo "== no binary" >> "$SUM"; exit 2; }

for r in 1 2; do
    X=$W/run$r
    rm -rf "$X"
    mkdir -p "$X/bin" "$X/out" || exit 2
    cp "$W/q/lmx" "$X/bin/lmx" && cp "$B/lmx.lmx" "$X/bin/lmx.lmx" || exit 2
    ( cd "$X/out" && ulimit -s 524288 && env LMX_QUARANTINE=1 timeout 1800 ../bin/lmx "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$PWD" > run.out 2> run.err )
    code=$?
    line=$(grep -a 'lm_e6\[16\] = ' "$X/out/lmx.c" 2>/dev/null | head -n 1 | cut -c1-160)
    echo "run$r (threshold $MIN, switch on): exit $code, lm_e6 line: ${line:-none}" >> "$SUM"
done
echo "== s1 min done" >> "$SUM"
cat "$SUM"
