#!/bin/sh
# tcc_casts.sh [<out folder>] : the table of TCC-CASTS.md. finds/tcc_casts.lm2 holds a method for every pair of the ten integer TYPEs
# (`return: (cast: (to) (x))` with x of the TYPE from) and calls each with seven values. The translator writes its C once; the pinned
# TinyCC, gcc -O1 and, where TCC2 names one, another TinyCC (the whole command) build it; the answers of each TinyCC are compared with gcc's.
# Prints one line a pair that differs, then the count. Exit 0: nothing differs; 1: some pair differs; 2: not built.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$HERE/../../../.." && pwd)
OUT=${1:-$REPO/build/cloud-fable-1/tcc-casts}
TOOL=${TOOL:-/home/mtk/k3-tool/lmx}
R=${LMX_TCC_ROOT:-/home/mtk/.local/opt/lmx-tcc-jammy/root}
ATOMIC=${ATOMIC:-/usr/lib/x86_64-linux-gnu/libatomic.so.1}
rm -rf "$OUT"; mkdir -p "$OUT/sources/test" "$OUT/product" || exit 2
printf 'recipe:\n    program: test\n    product: "lmx.c"\n    checks:\n' > "$OUT/sources/recipe.lm2"
cp "$HERE/tcc_casts.lm2" "$OUT/sources/program.lm2"
( cd "$OUT" && "$TOOL" "$OUT/sources/recipe.lm2" "$OUT/sources" "$OUT/sources/program.lm2" "$OUT/product" > tool.out 2>&1 ) || { echo "the translator refused: $(head -n 2 "$OUT/tool.out")"; exit 2; }
. "$REPO/tools/lmx_dev/target_row.sh"
lmx_target "$OUT/product/lmx.build" "$ATOMIC"
one() { # <name> <compiler command>
    name=$1; shift
    cp "$OUT/product/lmx.lmx" "$OUT/product/$name.lmx"
    "$@" $CFLAGS -o "$OUT/product/$name" "$OUT/product/lmx.c" $LIBS > "$OUT/$name.cc" 2>&1 || { echo "$name: the C is not built"; exit 2; }
    ( cd "$OUT/product" && "./$name" > "$OUT/$name.out" 2> "$OUT/$name.err" ) || { echo "$name: the program stopped"; exit 2; }
}
one gcc gcc -O1 -w
one tinycc "$R/usr/bin/tcc" "-B$R/usr/lib/x86_64-linux-gnu/tcc"
[ -z "${TCC2:-}" ] || one tinycc2 $TCC2
bad=0
for name in tinycc tinycc2; do
    [ -f "$OUT/$name.out" ] || continue
    n=$(paste -d'|' "$OUT/gcc.out" "$OUT/$name.out" | awk -F'|' -v N="$name" '$1 != $2 { n++; print N ": " $2 "   (gcc: " $1 ")" } END { print n + 0 > "/dev/stderr" }' 2> "$OUT/$name.count")
    [ -z "$n" ] || echo "$n"
    echo "$name: $(cat "$OUT/$name.count") of $(wc -l < "$OUT/gcc.out") pairs differ from gcc"
    [ "$(cat "$OUT/$name.count")" = 0 ] || bad=1
done
exit $bad
