#!/bin/bash
# run_program.sh CHECKOUT TOOL PROGRAM OUT (haiku, 24 December 2026): one program through the tool, then TinyCC as the acceptance driver compiles
# its product (flags: the target row of the tool's lmx.build, LMX_LIBRARIES the vendor folder, libatomic by its file), then the product's run.
# Prints: the tool's exit and its first stderr line, the compiler's exit and first line, the product's exit (the method's value as the program exits).
set -u
CK=$1; TOOL=$2; PROG=$3; OUT=$4
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
rm -rf "$OUT"; mkdir -p "$OUT/sources" "$OUT/product" || exit 2
printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > "$OUT/sources/recipe.lm2"
cp "$PROG" "$OUT/sources/program.lm2"
( cd "$OUT" && exec "$TOOL" "$OUT/sources/recipe.lm2" "$OUT/sources" "$OUT/sources/program.lm2" "$OUT/product" > "$OUT/tool.out" 2> "$OUT/tool.err" ); TE=$?
echo "tool exit $TE; tool stderr: $(head -n 3 "$OUT/tool.err" | tr '\n' '|' | cut -c1-300)"
[ "$TE" -eq 0 ] || exit 0
export LMX_LIBRARIES="$CK/third_party/lmx_c99_compact/vendor"
. "$CK/tools/lmx_dev/target_row.sh"
lmx_target "$(dirname "$TOOL")/lmx.build" "$ATOMIC"
[ -d "$LMX_LIBRARIES/decnumber" ] && CFLAGS="$CFLAGS -I$LMX_LIBRARIES/decnumber"
[ -d "$LMX_LIBRARIES/sqlite3" ] && CFLAGS="$CFLAGS -I$LMX_LIBRARIES/sqlite3"
( ulimit -v 1241088 && exec timeout 300 "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$OUT/product/lmx" "$OUT/product/lmx.c" $LMX_CSOURCES $LIBS > "$OUT/compile.out" 2>&1 ); CE=$?
echo "tcc exit $CE; first line: $(grep -m1 -v '^[[:space:]]*$' "$OUT/compile.out" | cut -c1-200)"
[ "$CE" -eq 0 ] || exit 0
( cd "$OUT" && ulimit -v 1241088 && exec timeout 120 "$OUT/product/lmx" > "$OUT/run.out" 2> "$OUT/run.err" ); RE=$?
echo "product exit $RE; run.out: $(head -n 2 "$OUT/run.out" | tr '\n' '|' | cut -c1-200)"
