#!/bin/sh
# run_find_mac.sh TOOL PROGRAM.lm2 OUT_DIR : the translator road of one program, as cloud-fable-1's run_find.sh does it, for a Mac
# (no timeout(1): the run is cut by perl's alarm; C is built by gcc). Prints the tool's words if it refuses, else the program's exit.
set -u
TOOL=$(cd "$(dirname "$1")" && pwd)/$(basename "$1"); FILE=$(cd "$(dirname "$2")" && pwd)/$(basename "$2"); OUT=$3
REPO=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
rm -rf "$OUT"; mkdir -p "$OUT/sources/test" "$OUT/product" || exit 2
printf 'recipe:\n    program: test\n    product: "lmx.c"\n    checks:\n' > "$OUT/sources/recipe.lm2"
cp "$FILE" "$OUT/sources/program.lm2"
( cd "$OUT" && "$TOOL" "$OUT/sources/recipe.lm2" "$OUT/sources" "$OUT/sources/program.lm2" "$OUT/product" > tool.out 2>&1 ) || { grep -v '^tool: text' "$OUT/tool.out" | head -n 5; echo "TOOL REFUSED"; exit 3; }
. "$REPO/tools/lmx_dev/target_row.sh"
lmx_target "$OUT/product/lmx.build" ""
gcc -O1 -w $CFLAGS -o "$OUT/product/lmx" "$OUT/product/lmx.c" $LIBS > "$OUT/cc.out" 2>&1 || { grep -m 3 'error' "$OUT/cc.out"; echo "C NOT BUILT"; exit 4; }
cd "$OUT/product" && perl -e 'alarm 60; exec @ARGV' ./lmx; echo "PROGRAM EXIT $?"
