#!/bin/sh
# q65-check.sh P1 OUT (helper, 29 December 2026; a check of the one line of the header that differed under the threshold 4096). P1 is the folder of product 1
# (lmx.c, lmx.build, lmx.lmx) of a tree of the check. The quarantined tool is made with the DEFAULT threshold (65536; quarantine.py and quarantine_pages.py as
# they are, TinyCC, the product's switches) and translates the same kernel with LMX_QUARANTINE=1 and the text beside it (tool.lmx). Its C is compared byte for
# byte with product 1's C; the header line (the writer field: 0 where the text beside the binary cannot be read or memory is short) is printed for both.
# Results in OUT/summary.txt. Through room_wsl_q.sh.
set -u
P1=$1
OUT=$2
TREE=$3
REPO=/mnt/c/Nyasha_Planet/LMX
H=$REPO/dev/k3-work/helper/quarantine
TK=/tmp/k3-tree-sonnet-s232s
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
SUM=$OUT/summary.txt
K=$TREE/lmx-dev/kernel-3

rm -rf "$OUT"
mkdir -p "$OUT/q" "$OUT/run" || exit 2
echo "product 1: $P1" > "$SUM"
cp "$P1/lmx.c" "$P1/lmx.build" "$P1/lmx.lmx" "$OUT/q/" || exit 2
python3 -I "$H/quarantine.py" "$OUT/q/lmx.c" "$OUT/q/lmx-q.c" >> "$SUM" 2>&1 || { echo "== quarantine failed" >> "$SUM"; exit 2; }
python3 -I "$H/quarantine_pages.py" "$OUT/q/lmx-q.c" "$OUT/q/lmx-qp.c" >> "$SUM" 2>&1 || { echo "== quarantine_pages failed" >> "$SUM"; exit 2; }
cd "$TK" || exit 2
HERE=$TK/tools/lmx_dev
CHECKOUT=$TK
TAB=$(printf '\t')
export HERE CHECKOUT TAB ATOMIC
. tools/lmx_dev/target_row.sh
lmx_target "$OUT/q/lmx.build" "$ATOMIC" || { echo "== lmx_target failed" >> "$SUM"; exit 2; }
( ulimit -v $((1212 * 1024)) && exec "$TCC" -B"$TCC_LIBDIR" -g $CFLAGS -o "$OUT/q/tool" "$OUT/q/lmx-qp.c" $LIBS ) > "$OUT/q/build.out" 2>&1
echo "TinyCC build (default threshold): exit $?" >> "$SUM"
[ -x "$OUT/q/tool" ] || { tail -n 4 "$OUT/q/build.out" >> "$SUM"; echo "== no binary" >> "$SUM"; exit 2; }
cp "$P1/lmx.lmx" "$OUT/run/tool.lmx" || exit 2
cp "$OUT/q/tool" "$OUT/run/tool" || exit 2
cd "$OUT/run" || exit 2
LMX_QUARANTINE=1 timeout 5400 ./tool "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$PWD" > run.out 2> run.err
code=$?
echo "quarantined tool (default threshold, LMX_QUARANTINE=1) translates the kernel: exit $code" >> "$SUM"
echo "header product 1: $(sed -n 2p "$P1/lmx.c")" >> "$SUM"
echo "header quarantined: $(sed -n 2p lmx.c 2>/dev/null)" >> "$SUM"
if cmp -s "$P1/lmx.c" lmx.c; then echo "C: SAME as product 1 (byte for byte)" >> "$SUM"; else echo "C: DIFF $(cmp "$P1/lmx.c" lmx.c 2>&1 | head -n 1)" >> "$SUM"; fi
echo "== q65 check done" >> "$SUM"
cat "$SUM"
