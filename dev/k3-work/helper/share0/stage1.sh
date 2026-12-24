#!/bin/sh
# helper, 24 December 2026: share 0, stage 1. The small product P0 is the acceptance's own product of one small case (fold_bases, components
# kernel test, no targets, the program file one root line FoldBases\run()): prepared by prepare_case.sh of join184, translated by the join184
# tool (its generation 2), built by TinyCC with the flags of the generations, run once. Prints the kernel_end of its main.
set -u
TOOL=/tmp/k3-coder-fast-j184/generations/b/3/lmx
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
KERNEL3=/tmp/k3-tree-opus-j184/lmx-dev/kernel-3
OUT=/tmp/k3-helper-share0
rm -rf "$OUT/case" "$OUT/p0" && mkdir -p "$OUT/case" "$OUT/p0" || exit 2
sh /tmp/k3-tree-opus-j184/tools/lmx_dev/prepare_case.sh "$KERNEL3" "$OUT/case/sources" "$KERNEL3/tests/fold_bases.lm2" 'FoldBases\run' > "$OUT/case/prepare.out" 2>&1
echo "prepare exit $?"
cat "$OUT/case/sources/program.lm2" | head -n 3
"$TOOL" "$OUT/case/sources/recipe.lm2" "$OUT/case/sources" "$OUT/case/sources/program.lm2" "$OUT/p0" > "$OUT/p0/translate.out" 2>&1
echo "translate exit $?"
ls "$OUT/p0" | tr '\n' ' '; echo
"$TCC" -B"$TCC_LIBDIR" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 \
    -o "$OUT/p0/lmx" "$OUT/p0/lmx.c" "$ATOMIC" -lm > "$OUT/p0/compile.out" 2>&1
echo "compile exit $? (warnings: $(grep -c warning "$OUT/p0/compile.out"))"
echo "kernel_end lines in the main:"
grep -n "kernel_end" "$OUT/p0/lmx.c" | tail -n 4 | cut -c1-160
echo "run P0:"
cd "$OUT/p0" && ./lmx > run.out 2> run.err; echo "exit $?"
head -c 300 run.out; echo; head -c 300 run.err
echo "lmx.lmx bytes: $(wc -c < "$OUT/p0/lmx.lmx")"
