#!/bin/bash
# row_run.sh TREE TOOL TESTFILE ENTRY OUT   (haiku, 28 December 2026: ONE program of a tree, the acceptance's way)
# TREE: an extracted checkout (its lmx-dev/kernel-3/tests/TESTFILE is the program's file); TOOL: the translator; ENTRY: e.g. LexerCheck\run.
# Steps: prepare_program (the tool's own prepare program), prepare_case (as the acceptance does), translation by TOOL,
# compile with TinyCC (flags of the tool's lmx.build, as the judge does), run with LMX_KERNEL_TEST_ROOT=TREE (the files the test reads).
# OUT gets: prepare/, sources/, product/, tr.rc, cc.rc, run.rc, run.out, run.err. Each step stops the chain on its own failure.
set -u
TREE=$1
TOOL=$2
TESTFILE=$3
ENTRY=$4
OUT=$5
TREE=$(cd "$TREE" && pwd) || exit 2
LMXDEV=$TREE/tools/lmx_dev
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
rm -rf "$OUT" && mkdir -p "$OUT/prepare" || exit 2
OUT=$(cd "$OUT" && pwd)
PK=$(sh "$LMXDEV/prepare_program.sh" "$TOOL" 2> "$OUT/prepare/prepare-program.note") || { echo "no prepare program: $(tail -n 1 "$OUT/prepare/prepare-program.note")"; exit 2; }
cp "$PK" "$OUT/prepare/prepare-program" && cp "$PK.lmx" "$OUT/prepare/prepare-program.lmx" || exit 2
if ! ( env -u LMX_CASE_CLOSURE LMX_PREPARE="$OUT/prepare/prepare-program" LMX_DEV_TOOLS="$LMXDEV" sh "$LMXDEV/prepare_case.sh" "$TREE/lmx-dev/kernel-3" "$OUT/sources" "$TREE/lmx-dev/kernel-3/tests/$TESTFILE" "$ENTRY" ) > "$OUT/prepare.out" 2> "$OUT/prepare.err"; then
    echo "prepare refused: $(grep -m1 . "$OUT/prepare.err" | cut -c1-200)"
    exit 3
fi
mkdir -p "$OUT/product" || exit 2
"$TOOL" "$OUT/sources/recipe.lm2" "$OUT/sources" "$OUT/sources/program.lm2" "$OUT/product" > "$OUT/tr.out" 2> "$OUT/tr.err"
echo $? > "$OUT/tr.rc"
echo "translate exit $(cat "$OUT/tr.rc")"
[ "$(cat "$OUT/tr.rc")" = 0 ] || { grep -m3 . "$OUT/tr.err" | cut -c1-200; exit 4; }
. "$LMXDEV/target_row.sh"
lmx_target "$(dirname "$TOOL")/lmx.build" "$ATOMIC"
( cd "$OUT/product" && ulimit -v $((1212 * 1024)) && timeout 900 "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o lmx lmx.c $LMX_CSOURCES $LIBS ) > "$OUT/cc.out" 2>&1
echo $? > "$OUT/cc.rc"
echo "compile exit $(cat "$OUT/cc.rc")"
[ "$(cat "$OUT/cc.rc")" = 0 ] || { tail -n 4 "$OUT/cc.out" | cut -c1-200; exit 5; }
(
    export LMX_KERNEL_TEST_ROOT="$TREE"
    cd "$OUT/product" && ulimit -v $((1212 * 1024)) && timeout 900 ./lmx
) > "$OUT/run.out" 2> "$OUT/run.err"
echo $? > "$OUT/run.rc"
echo "run exit $(cat "$OUT/run.rc")"
exit 0
