#!/bin/sh
# builder-check.sh (helper, 29 December 2026; opus's check of the builder's tree with the quarantine at the threshold 4096). The tree is fifth's apply_all.py
# --t1 on refs/opus/232F (/tmp/k3-helper-builder/tree). The release tool translates its kernel into product 1 (lmx.c, lmx.build, lmx.lmx); product 1 is
# built by TinyCC with its own switches; the quarantined tool is made from it (quarantine.py, quarantine_pages.py, threshold 4096, TinyCC). The quarantined
# tool translates the tree's kernel with LMX_QUARANTINE=1. A crash (exit 128 and more) gets a gdb backtrace. Results in $W/summary.txt. Through room_wsl_q.sh.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
H=$REPO/dev/k3-work/helper/quarantine
T=/tmp/k3-helper-builder/tree
K=$T/lmx-dev/kernel-3
RELEASE=/home/mtk/k3-tool/lmx
TK=/tmp/k3-tree-sonnet-s232s
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
W=/tmp/k3-helper-bcheck
SUM=$W/summary.txt

rm -rf "$W"
mkdir -p "$W/p1" "$W/q" "$W/run" || exit 2
echo "tree: $T (apply_all.py --t1 on refs/opus/232F)" > "$SUM"

# 1. product 1: the release tool translates the tree's kernel
cd "$W/p1" || exit 2
timeout 5400 "$RELEASE" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$PWD" > run.out 2> run.err
echo "release tool translates the kernel: exit $?, C $(wc -c < lmx.c 2>/dev/null) bytes" >> "$SUM"
[ -f lmx.c ] && [ -f lmx.build ] && [ -f lmx.lmx ] || { echo "== no product 1" >> "$SUM"; exit 2; }

# 2. product 1 built by TinyCC with its own switches (the tree's lmx.build, as the generations do)
cd "$TK" || exit 2
HERE=$TK/tools/lmx_dev
CHECKOUT=$TK
TAB=$(printf '\t')
export HERE CHECKOUT TAB ATOMIC
. tools/lmx_dev/target_row.sh
lmx_target "$W/p1/lmx.build" "$ATOMIC" || { echo "== lmx_target failed" >> "$SUM"; exit 2; }
( ulimit -v $((1212 * 1024)) && exec "$TCC" -B"$TCC_LIBDIR" -g $CFLAGS -o "$W/p1/tool" "$W/p1/lmx.c" $LIBS ) > "$W/p1/build.out" 2>&1
echo "TinyCC build of product 1: exit $?" >> "$SUM"
[ -x "$W/p1/tool" ] || { tail -n 4 "$W/p1/build.out" >> "$SUM"; echo "== no product 1 binary" >> "$SUM"; exit 2; }

# 3. the quarantined tool: quarantine.py with the threshold 4096, then quarantine_pages.py, built by TinyCC
cp "$W/p1/lmx.c" "$W/p1/lmx.build" "$W/p1/lmx.lmx" "$W/q/" || exit 2
python3 -I "$H/quarantine.py" "$W/q/lmx.c" "$W/q/lmx-q.c" >> "$SUM" 2>&1 || { echo "== quarantine failed" >> "$SUM"; exit 2; }
sed -i "s/^#define QUARANTINE_MIN_ 65536U\$/#define QUARANTINE_MIN_ 4096U/" "$W/q/lmx-q.c"
n=$(grep -c '^#define QUARANTINE_MIN_ 4096U$' "$W/q/lmx-q.c")
echo "threshold line set: $n" >> "$SUM"
[ "$n" = 1 ] || { echo "== threshold line not set" >> "$SUM"; exit 2; }
python3 -I "$H/quarantine_pages.py" "$W/q/lmx-q.c" "$W/q/lmx-qp.c" >> "$SUM" 2>&1 || { echo "== quarantine_pages failed" >> "$SUM"; exit 2; }
lmx_target "$W/q/lmx.build" "$ATOMIC" || { echo "== lmx_target failed (q)" >> "$SUM"; exit 2; }
( ulimit -v $((1212 * 1024)) && exec "$TCC" -B"$TCC_LIBDIR" -g $CFLAGS -o "$W/q/tool" "$W/q/lmx-qp.c" $LIBS ) > "$W/q/build.out" 2>&1
echo "TinyCC build of the quarantined tool: exit $?" >> "$SUM"
[ -x "$W/q/tool" ] || { tail -n 4 "$W/q/build.out" >> "$SUM"; echo "== no quarantined binary" >> "$SUM"; exit 2; }

# 4. the quarantined tool translates the tree's kernel, as the tool of the kernel does (its own text beside it)
cp "$W/p1/lmx.lmx" "$W/run/lmx.lmx" || exit 2
cp "$W/q/tool" "$W/run/tool" || exit 2
cd "$W/run" || exit 2
LMX_QUARANTINE=1 timeout 5400 ./tool "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$PWD" > run.out 2> run.err
code=$?
echo "quarantined tool translates the tree's kernel (threshold 4096, LMX_QUARANTINE=1): exit $code, C $(wc -c < lmx.c 2>/dev/null) bytes" >> "$SUM"
if [ "$code" -ge 128 ]; then
    LMX_QUARANTINE=1 timeout 900 gdb -batch -ex run -ex bt --args ./tool "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$PWD" > gdb.txt 2>&1
    echo "== gdb, first frames:" >> "$SUM"
    grep -E '^#[0-9]|received signal' gdb.txt | head -n 12 | cut -c1-240 >> "$SUM"
fi
echo "== builder check done" >> "$SUM"
cat "$SUM"
