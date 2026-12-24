#!/bin/sh
# helper, 24 December 2026: share 0, stage 2. P1 is the hand-made copy of P0 that reads only the program's text: its lmx.lmx is the text
# behind the kernel's items (cut.py, the boundary of the start), and its main says kernel_end = 0, so the start reads that text whole.
# Then the calls of one start of P0 and of P1 (k-calls-share0.sh: the counting build, no address randomization).
set -u
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/run/share0
OUT=/tmp/k3-helper-share0
N=$(grep -o 'kernel_end[)]* *= *[0-9]*' "$OUT/p0/lmx.c" | tail -n 1 | tr -dc 0-9)
echo "kernel_end of P0 main: $N"
[ -n "$N" ] || { echo "no kernel_end constant in the main of P0"; exit 2; }
rm -rf "$OUT/p1" && mkdir -p "$OUT/p1" || exit 2
python3 "$H/cut.py" "$OUT/p0/lmx.lmx" "$N" "$OUT/p1/lmx.lmx" || exit 2
sed -E 's/(kernel_end[)]* *= *)[0-9]+/\10/' "$OUT/p0/lmx.c" > "$OUT/p1/lmx.c"
echo "P1 main after the edit: $(grep -o 'kernel_end[)]* *= *[0-9]*' "$OUT/p1/lmx.c" | tail -n 1)"
"$TCC" -B"$TCC_LIBDIR" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 \
    -o "$OUT/p1/lmx" "$OUT/p1/lmx.c" "$ATOMIC" -lm > "$OUT/p1/compile.out" 2>&1
echo "P1 compile exit $?"
echo "run P0:"; (cd "$OUT/p0" && ./lmx > run.out 2> run.err; echo "exit $?"; head -c 200 run.out; head -c 200 run.err)
echo "run P1:"; (cd "$OUT/p1" && ./lmx > run.out 2> run.err; echo "exit $?"; head -c 200 run.out; head -c 200 run.err)
sh "$H/k-calls-share0.sh" "$OUT/p0" "$OUT/p1" 2>&1 | cut -c1-200
