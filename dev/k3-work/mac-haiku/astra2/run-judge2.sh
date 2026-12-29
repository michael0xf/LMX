#!/bin/bash
# run-judge2.sh TOOL SRC NAME FILE CALL: one of mac-opus's three rows built by TOOL with the sources SRC (its tests), output and exit kept (mac-haiku).
set -eu
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
OUT=$ROOT/build/mac-haiku/astra2/judge
mkdir -p "$OUT"
cd "$ROOT"
tool="$1"; src="$2"; name="$3"; file="$4"; call="$5"
work=$(mktemp -d); trap 'rm -rf "$work"' EXIT
. tools/lmx_dev/target_row.sh
lmx_target "$tool.build" ""
mkdir -p "$work/src/test" "$work/product"
cp "$src/tests/$file" "$work/src/test/"
printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$work/src/recipe.lm2"
printf '%s()\n' "$call" > "$work/src/program.lm2"
cd "$work/product"
"$tool" "$work/src/recipe.lm2" "$work/src" "$work/src/program.lm2" "$PWD" > "$OUT/$name.tool.txt" 2>&1
gcc $CFLAGS -I"$ROOT/third_party/sljit/sljit_src" -o lmx lmx.c $LIBS >> "$OUT/$name.tool.txt" 2>&1
set +e
./lmx > "$OUT/$name.out" 2>&1
echo "exit $?" >> "$OUT/$name.out"
cat "$OUT/$name.out"
