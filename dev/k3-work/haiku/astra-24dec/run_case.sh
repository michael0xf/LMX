#!/bin/bash
# run_case.sh CHECKOUT TOOL OUT MODE ARG… (haiku, 24 December 2026): one case through the tool, as Astra's replay runs it, with TinyCC for the C.
#   MODE plain   PROGRAM                       the program alone (recipe as the replay's trials)
#   MODE package PROGRAM PACKAGE OLD NEW       the program with one package whose text OLD is replaced by NEW in the copy (the replay's replace_in_copy)
#   MODE probe   SOURCE ENTRY                  a probe: prepare_case.sh of the kernel with the source as the program and ENTRY as its entry (the replay's probe branch)
# Prints the tool's exit and its stderr in order, the compiler's exit and first message, and the product's exit when it is built.
set -u
CK=$1; TOOL=$2; OUT=$3; MODE=$4; shift 4
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
rm -rf "$OUT"; mkdir -p "$OUT/sources" "$OUT/product" || exit 2
case "$MODE" in
  plain)
    printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > "$OUT/sources/recipe.lm2"
    cp "$1" "$OUT/sources/program.lm2" ;;
  package)
    PROG=$1; PKG=$2; OLD=$3; NEW=$4
    mkdir -p "$OUT/sources/draft"
    printf 'recipe:\n    packages: draft\n    product: "lmx.c"\n    checks:\n' > "$OUT/sources/recipe.lm2"
    cp "$PROG" "$OUT/sources/program.lm2"
    python3 -I -B -c 'import sys; s=open(sys.argv[1],"rb").read(); old=sys.argv[2].encode(); new=sys.argv[3].encode(); open(sys.argv[4],"wb").write(s.replace(old,new))' "$CK/$PKG" "$OLD" "$NEW" "$OUT/sources/draft/$(basename "$PKG")" ;;
  probe)
    SRC=$1; ENTRY=$2
    mkdir -p "$OUT/inputs"; cp "$SRC" "$OUT/inputs/probe.lm2"
    LMX_CASE_WAY=short sh "$CK/tools/lmx_dev/prepare_case.sh" "$CK/lmx-dev/kernel-3" "$OUT/sources" "$OUT/inputs/probe.lm2" "$ENTRY" > "$OUT/prepare.out" 2>&1 || { echo "prepare_case.sh failed: $(tail -n 1 "$OUT/prepare.out")"; exit 0; } ;;
  *) echo "unknown mode $MODE"; exit 2 ;;
esac
( cd "$OUT" && exec "$TOOL" "$OUT/sources/recipe.lm2" "$OUT/sources" "$OUT/sources/program.lm2" "$OUT/product" > "$OUT/tool.out" 2> "$OUT/tool.err" ); TE=$?
echo "tool exit $TE"
echo "tool stderr (in order):"; cat "$OUT/tool.err" | sed 's/^/    | /'
[ -s "$OUT/tool.err" ] || echo "    (empty)"
echo "tool stdout lines: $(wc -l < "$OUT/tool.out")"
[ "$TE" -eq 0 ] || exit 0
export LMX_LIBRARIES="$CK/third_party/lmx_c99_compact/vendor"
. "$CK/tools/lmx_dev/target_row.sh"
lmx_target "$(dirname "$TOOL")/lmx.build" "$ATOMIC"
[ -d "$LMX_LIBRARIES/decnumber" ] && CFLAGS="$CFLAGS -I$LMX_LIBRARIES/decnumber"
[ -d "$LMX_LIBRARIES/sqlite3" ] && CFLAGS="$CFLAGS -I$LMX_LIBRARIES/sqlite3"
( ulimit -v 1241088 && exec timeout 300 "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$OUT/product/lmx" "$OUT/product/lmx.c" $LMX_CSOURCES $LIBS > "$OUT/compile.out" 2>&1 ); CE=$?
echo "tcc exit $CE"; echo "tcc first message: $(grep -m1 -v '^[[:space:]]*$' "$OUT/compile.out" | cut -c1-240)"
[ "$CE" -eq 0 ] || exit 0
( cd "$OUT" && ulimit -v 1241088 && exec timeout 120 "$OUT/product/lmx" > "$OUT/run.out" 2> "$OUT/run.err" ); RE=$?
echo "product exit $RE"
