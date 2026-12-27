#!/bin/sh
# Compile and execute the package through the Tool, without a server.
set -eu
[ "$#" = 2 ] || { echo "usage: check.sh TOOL OUT" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
mkdir -p "$2"
out=$(cd "$2" && pwd)
mkdir -p "$out/src/modules" "$out/src/db" "$out/product"
cp "$here/../db.lm2" "$out/src/db/"
cp "$here/check.lm2" "$out/src/modules/"
printf '%s\n' 'DbClientCheck.offline\run()' > "$out/src/program.lm2"
printf '%s\n' 'recipe:' '    packages: modules db' '    product: "lmx.c"' '    checks:' > "$out/src/recipe.lm2"
"$1" "$out/src/recipe.lm2" "$out/src" "$out/src/program.lm2" "$out/product"
. "$root/tools/lmx_dev/target_row.sh"
. "$root/tools/lmx_dev/packages.sh"
if [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
    ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
fi
lmx_target "$(dirname "$1")/lmx.build" "${ATOMIC:-}"
LMX_LIBRARIES=$root/third_party/lmx_c99_compact/vendor
: > "$out/rows"
packages_write "$here/.." db "$out/rows" || exit 2
packages_apply "$out/rows" "$out/product/lmx.c"
${CC:-tcc} $CFLAGS -std=c99 -o "$out/product/lmx" "$out/product/lmx.c" $LIBS
"$out/product/lmx"
