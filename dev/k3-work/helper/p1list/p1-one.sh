#!/bin/sh
# helper, 24 December 2026: the program-only start of ONE acceptance product (join188's), the hand-made copy of P1: its text is cut at its
# kernel_end items (cut.py, the item rule of kernel/splice.lm2), the constant kernel_end of its main is set to 0, and the product is built by
# TinyCC with the generations' flags and run once with no arguments. Outputs in $2: status (compile exit), exit.txt, run.out, run.err, cut.out.
# Usage: p1-one.sh CASE_FOLDER OUT_FOLDER   (CASE_FOLDER holds product/lmx.c and product/lmx.lmx)
set -u
C=$1
O=$2
CUT=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/share0/cut.py
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
rm -rf "$O" && mkdir -p "$O" || exit 2
K=$(grep -o 'kernel_end[)]* *= *[0-9]*' "$C/product/lmx.c" | tail -n 1 | tr -dc 0-9)
if [ -z "$K" ]; then
    echo "no-kernel_end" > "$O/status"
    exit 0
fi
python3 -B "$CUT" "$C/product/lmx.lmx" "$K" "$O/lmx.lmx" > "$O/cut.out" 2>&1 || { echo "cut-failed" > "$O/status"; exit 0; }
sed -E 's/(kernel_end[)]* *= *)[0-9]+/\10/' "$C/product/lmx.c" > "$O/lmx.c"
# the acceptance's own flags for the tree it ran on (join188): the sljit and the decNumber include folders when they are there
TREE=${TREE:-/tmp/k3-tree-opus-j188}
INC=""
[ -d "$TREE/third_party/sljit/sljit_src" ] && INC="$INC -I$TREE/third_party/sljit/sljit_src"
[ -d "$TREE/third_party/lmx_c99_compact/vendor/decnumber" ] && INC="$INC -I$TREE/third_party/lmx_c99_compact/vendor/decnumber"
"$TCC" -B"$TCC_LIBDIR" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 $INC \
    -o "$O/lmx" "$O/lmx.c" "$ATOMIC" -lm > "$O/compile.out" 2>&1
echo "compile $?" > "$O/status"
if [ -x "$O/lmx" ]; then
    # run as the acceptance runs a product (driver line 178): from the checkout, with its root and modules and the case's name
    MODULES=$(cd "$TREE" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 2>/dev/null | tr '\n' ';' | sed 's/;$//')
    mkdir -p "$O/built"
    (cd "$TREE" && ulimit -v 1241088 && env LMX_KERNEL_TEST_ROOT="$TREE" LMX_KERNEL_TEST_MODULES="$MODULES" LMX_KERNEL_TEST_CASE="$(basename "$C")" \
        LMX_KERNEL_TEST_OUT="$O/built" timeout 120 "$O/lmx" > "$O/run.out" 2> "$O/run.err"; echo "exit $?" > "$O/exit.txt")
fi
# the C and the binary are large: only the text and the outputs stay
rm -f "$O/lmx.c" "$O/lmx"
