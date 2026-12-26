#!/bin/sh
# helper, 26 December 2026: CONTROL for the trial of rows1 (not a green). The same trial copy as rows1-trial-stat.sh, but the expectation
# of the folder kind is changed from 2 to 3 in the copy. If the checks really run, the exit is 4 (the bit of the folder kind) and nothing
# else. Writes only under /tmp/share-trial-helper/cases/rows1/control.
set -u
W=/tmp/share-trial-helper/cases/rows1
HERE=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
T=$W/control
rm -rf "$T" && mkdir -p "$T/run" || exit 2
sed -e 's/^    stat info = (stat){0};$/    struct stat info = (struct stat){0};/' -e 's/^    if (folder_kind != 2) {$/    if (folder_kind != 3) {/' "$W/product/lmx.c" > "$T/lmx.c" || exit 2
echo "patched lines: $(diff "$W/product/lmx.c" "$T/lmx.c" | grep -c '^>')"
cp "$W/product/lmx.lmx" "$T/lmx.lmx" || exit 2
. "$HERE/target_row.sh"
. "$HERE/packages.sh"
lmx_target "$W/product/lmx.build" "$ATOMIC"
packages_apply "$W/sources.packages"
( ulimit -v $((1212 * 1024)) && exec timeout 300 "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$T/lmx" "$T/lmx.c" $LMX_CSOURCES $LIBS > "$T/compile.out" 2>&1 )
echo "compile exit $? (warnings: $(grep -c -i warning "$T/compile.out"))"
[ -x "$T/lmx" ] || { echo "no binary"; exit 4; }
cd "$T/run" && ( ulimit -v $((1212 * 1024)) && exec timeout 120 "$T/lmx" > "$T/run.out" 2> "$T/run.err" )
echo "run exit $? (expected 4: only the folder-kind bit)"
echo "--- run folder after the run:"; ls -la "$T/run" | tail -n +4
