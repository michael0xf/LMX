#!/bin/sh
# tool-quar.sh TOOLDIR TREE OUT (helper, 29 December 2026; opus's order: the tool of 232x translating its kernel under the quarantine): TOOLDIR is the
# generation's b/3 folder (lmx.c, lmx.build, lmx.lmx); TREE is the opus tree of the same kernel (read only). The tool's C is changed by quarantine.py,
# built with gcc -O0 -g and its own switches, and translates the kernel of TREE twice: with LMX_QUARANTINE=1 (a given-back chunk is never freed: a read
# falls at once) and without it. Results in OUT/summary.txt; a crash gets a gdb backtrace. Through room_wsl.sh.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
H=$REPO/dev/k3-work/helper/quarantine
TD=$1; TREE=$2; OUT=$3
SUM=$OUT/summary.txt
K=$TREE/lmx-dev/kernel-3
rm -rf "$OUT"
mkdir -p "$OUT/q" "$OUT/run-on" "$OUT/run-off" || exit 2
cp "$TD/lmx.c" "$OUT/q/lmx.c" && cp "$TD/lmx.build" "$OUT/q/lmx.build" && cp "$TD/lmx.lmx" "$OUT/q/lmx.lmx" || exit 2
echo "tool C: $(wc -c < "$TD/lmx.c") bytes; tree: $TREE" > "$SUM"
python3 -I "$H/quarantine.py" "$OUT/q/lmx.c" "$OUT/q/lmx-q.c" >> "$SUM" 2>&1 || { echo "== quarantine transform failed" >> "$SUM"; exit 2; }
HERE=$TREE/tools/lmx_dev
CHECKOUT=$TREE
TAB=$(printf '\t')
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export HERE CHECKOUT TAB ATOMIC
cd "$TREE" || exit 2
. tools/lmx_dev/target_row.sh
lmx_target "$OUT/q/lmx.build" "$ATOMIC" || { echo "== lmx_target failed" >> "$SUM"; exit 2; }
gcc -std=gnu11 -O0 -g -w $CFLAGS -o "$OUT/q/lmx" "$OUT/q/lmx-q.c" $LMX_CSOURCES $LIBS > "$OUT/q/build.out" 2>&1
echo "gcc -O0 -g build of the quarantined tool: exit $?" >> "$SUM"
[ -x "$OUT/q/lmx" ] || { tail -n 4 "$OUT/q/build.out" >> "$SUM"; echo "== no binary" >> "$SUM"; exit 2; }
for mode in on off; do
    d=$OUT/run-$mode
    if [ "$mode" = on ]; then SW="LMX_QUARANTINE=1"; else SW="X=1"; fi
    ( cd "$d" && exec env $SW timeout 5400 "$OUT/q/lmx" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$d" > run.out 2> run.err )
    code=$?
    echo "tool translates its kernel, switch $mode: exit $code, C $(wc -c < "$d/lmx.c" 2>/dev/null) bytes" >> "$SUM"
    if [ "$code" -ge 128 ] && [ "$mode" = on ]; then
        ( cd "$d" && env $SW timeout 900 gdb -batch -ex run -ex bt --args "$OUT/q/lmx" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$d" > gdb.txt 2>&1 )
        echo "== gdb (switch on), first frames:" >> "$SUM"
        grep -E '^#[0-9]|received signal' "$d/gdb.txt" 2>/dev/null | head -n 10 | cut -c1-220 >> "$SUM"
    fi
done
echo "== tool quarantine done" >> "$SUM"
cat "$SUM"
