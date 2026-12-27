#!/bin/sh
# From the checkout root: CC=gcc sh lmx-dev/libraries/db/tests/rows.sh TOOL NEW_DIR
set -eu
[ "$#" = 2 ] || { echo "usage: rows.sh TOOL NEW_DIR" >&2; exit 2; }
db=$(cd "$(dirname "$0")/.." && pwd)
mkdir "$2"
out=$(cd "$2" && pwd)
mkdir -p "$out/src/modules" "$out/product"
cp "$db/tests/rows.lm2" "$out/src/modules/"
printf '%s\n' 'DbRows.test\run()' >"$out/src/program.lm2"
printf '%s\n' 'recipe:' '    packages: modules' '    product: "lmx.c"' '    checks:' >"$out/src/recipe.lm2"
"$1" "$out/src/recipe.lm2" "$out/src" "$out/src/program.lm2" "$out/product"
. tools/lmx_dev/target_row.sh
lmx_target "$(dirname "$1")/lmx.build" "${ATOMIC:-}"
${CC:-gcc} $CFLAGS -std=c99 -I"$db" -Ithird_party/lmx_c99_compact/vendor/sqlite3 \
    "$out/product/lmx.c" "$db/rows.c" -o "$out/product/lmx" $LIBS
cd "$out/product"
./lmx
