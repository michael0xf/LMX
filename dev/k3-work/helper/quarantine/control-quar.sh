#!/bin/sh
# control-quar.sh TAR OUT (helper, 29 December 2026; opus's control of the quarantine): one commit of the kernel (TAR = git archive of the commit: lmx-dev,
# tools, seed) is translated by the release tool (generation 1, /home/mtk/k3-tool/lmx); the product's C is changed by quarantine.py, built with gcc -O0 -g
# and the tool's own switches (lmx.build of its translation), and then translates the same kernel with LMX_QUARANTINE=1 (a chunk given back is never
# freed: the next read falls) and, for comparison, without the switch. Results in OUT/summary.txt; a crash gets a gdb backtrace. Through room_wsl.sh.
# Expected by opus: 48df83fd7 (S1, the fault) must fall with the switch; 131da0f47 must not.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
H=$REPO/dev/k3-work/helper/quarantine
TAR=$1; OUT=$2
REL=/home/mtk/k3-tool/lmx
SUM=$OUT/summary.txt
rm -rf "$OUT"
mkdir -p "$OUT/tree" || exit 2
tar -x -f "$TAR" -C "$OUT/tree" || exit 2
ln -s /tmp/k3-tree-sonnet-232/third_party "$OUT/tree/third_party" || exit 2
K=$OUT/tree/lmx-dev/kernel-3
echo "kernel: $(wc -l < $K/kernel/arena.lm2 2>/dev/null) lines of arena.lm2" > "$SUM"
# (1) product 1 of this kernel: the release tool translates it
mkdir -p "$OUT/p1" && cd "$OUT/p1" || exit 2
timeout 3600 "$REL" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$OUT/p1" > run.out 2> run.err
echo "release tool translates the kernel: exit $?, C $(wc -c < lmx.c 2>/dev/null) bytes, text $(wc -c < lmx.lmx 2>/dev/null) bytes" >> "$SUM"
[ -f lmx.c ] && [ -f lmx.build ] || { echo "== no product 1" >> "$SUM"; exit 2; }
# (2) the same C with the quarantine, built with its own switches
mkdir -p "$OUT/q" && cp "$OUT/p1/lmx.c" "$OUT/q/lmx.c" || exit 2
python3 -I "$H/quarantine.py" "$OUT/q/lmx.c" "$OUT/q/lmx-q.c" >> "$SUM" 2>&1 || { echo "== quarantine transform failed" >> "$SUM"; exit 2; }
HERE=$OUT/tree/tools/lmx_dev
CHECKOUT=$OUT/tree
TAB=$(printf '\t')
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export HERE CHECKOUT TAB ATOMIC
cd "$OUT/tree" || exit 2
. tools/lmx_dev/target_row.sh
lmx_target "$OUT/p1/lmx.build" "$ATOMIC" || { echo "== lmx_target failed" >> "$SUM"; exit 2; }
gcc -std=gnu11 -O0 -g -w $CFLAGS -o "$OUT/q/lmx" "$OUT/q/lmx-q.c" $LMX_CSOURCES $LIBS > "$OUT/q/build.out" 2>&1
echo "gcc -O0 -g build of the quarantined product 1: exit $?" >> "$SUM"
[ -x "$OUT/q/lmx" ] || { tail -n 4 "$OUT/q/build.out" >> "$SUM"; echo "== no binary" >> "$SUM"; exit 2; }
cp "$OUT/p1/lmx.lmx" "$OUT/q/lmx.lmx"
# (3) the quarantined product translates the kernel again: without the switch, then with it
for mode in off on; do
    d=$OUT/run-$mode
    mkdir -p "$d" || exit 2
    if [ "$mode" = on ]; then SW="LMX_QUARANTINE=1"; else SW="X=1"; fi
    ( cd "$d" && exec env $SW timeout 3600 "$OUT/q/lmx" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$d" > run.out 2> run.err )
    code=$?
    echo "quarantined product translates the kernel, switch $mode: exit $code, C $(wc -c < "$d/lmx.c" 2>/dev/null) bytes" >> "$SUM"
    if [ "$code" -ge 128 ] && [ "$mode" = on ]; then
        ( cd "$d" && env $SW timeout 900 gdb -batch -ex run -ex bt --args "$OUT/q/lmx" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$d" > gdb.txt 2>&1 )
        echo "== gdb (switch on), first frames:" >> "$SUM"
        grep -E '^#[0-9]|received signal' "$d/gdb.txt" 2>/dev/null | head -n 10 | cut -c1-220 >> "$SUM"
    fi
done
echo "== control done" >> "$SUM"
cat "$SUM"
