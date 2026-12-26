#!/bin/sh
# helper, 26 December 2026: TRIAL ONLY, not a green of the pipeline. The generated C of case rows1 (build_case.sh, the candidate kernel)
# with its one line `stat info = (stat){0};` written as `struct stat info = (struct stat){0};`, because the translator does not write the
# struct tag for stat (L1Text struct_tag: timespec and dirent only). Then compiled with the same TinyCC and flags as build_case.sh and run in
# a fresh run folder. Writes only under /tmp/share-trial-helper/cases/rows1/trial.
set -u
W=/tmp/share-trial-helper/cases/rows1
HERE=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
T=$W/trial
rm -rf "$T" && mkdir -p "$T/run" || exit 2
sed 's/^    stat info = (stat){0};$/    struct stat info = (struct stat){0};/' "$W/product/lmx.c" > "$T/lmx.c" || exit 2
# the program's text is read beside the binary, under its name with the ending .lmx (the product has it as lmx.lmx)
cp "$W/product/lmx.lmx" "$T/lmx.lmx" || exit 2
echo "patched lines: $(diff "$W/product/lmx.c" "$T/lmx.c" | grep -c '^>')"
. "$HERE/target_row.sh"
. "$HERE/packages.sh"
lmx_target "$W/product/lmx.build" "$ATOMIC"
packages_apply "$W/sources.packages"
( ulimit -v $((1212 * 1024)) && exec timeout 300 "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$T/lmx" "$T/lmx.c" $LMX_CSOURCES $LIBS > "$T/compile.out" 2>&1 )
echo "compile exit $? (warnings: $(grep -c -i warning "$T/compile.out"))"
head -n 8 "$T/compile.out" | cut -c1-240
[ -x "$T/lmx" ] || { echo "no binary"; exit 4; }
cd "$T/run" && ( ulimit -v $((1212 * 1024)) && exec timeout 120 "$T/lmx" > "$T/run.out" 2> "$T/run.err" )
echo "run exit $?"
echo "--- run.out:"; head -c 300 "$T/run.out"
echo "--- run.err:"; head -c 300 "$T/run.err"
echo "--- run folder after the run:"; ls -la "$T/run"
