#!/bin/bash
# instr-file.sh TOOL FILE TAG: the program FILE (IdleLarge.run, as idle_l11) built by TOOL, then three runs of ./lmx under /usr/bin/time -l (mac-haiku, 2 January 2027).
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
TOOL=$1; FILE=$2; TAG=$3
OUT=$ROOT/build/mac-haiku/probes/instr/$TAG
mkdir -p "$OUT"
cd "$ROOT" || exit 1
. tools/lmx_dev/target_row.sh
lmx_target "$TOOL.build" ""
SRC=$OUT/src; PRODUCT=$OUT/product
rm -rf "$SRC" "$PRODUCT"; mkdir -p "$SRC/test" "$PRODUCT"
cp "$FILE" "$SRC/test/"
printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$SRC/recipe.lm2"
printf 'IdleLarge.run()\n' > "$SRC/program.lm2"
cd "$PRODUCT" || exit 1
"$TOOL" "$SRC/recipe.lm2" "$SRC" "$SRC/program.lm2" "$PWD" > "$OUT/build.tool.txt" 2>&1
gcc $CFLAGS -I"$ROOT/third_party/sljit/sljit_src" -o lmx lmx.c $LIBS >> "$OUT/build.tool.txt" 2>&1 || echo "gcc exit $?" >> "$OUT/build.tool.txt"
for k in 1 2 3; do
  /usr/bin/time -l ./lmx > "$OUT/run$k.out" 2> "$OUT/run$k.time"; echo "exit $?" >> "$OUT/run$k.out"
done
echo "instr $TAG done $(date '+%H:%M:%S')" >> "$ROOT/build/mac-haiku/probes/steps.txt"
