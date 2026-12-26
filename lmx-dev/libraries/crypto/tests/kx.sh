#!/bin/sh
# Run the same key exchange as the operator reference with the project's Tool.
set -eu
test "$#" = 1 || { echo 'usage: sh kx.sh TOOL' >&2; exit 2; }
tool=$(realpath "$1")
pkg=$(cd "$(dirname "$0")/.." && pwd)
root=$(cd "$pkg/../../.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
mkdir -p "$work/src/modules" "$work/src/crypto" "$work/out"
cp "$pkg/crypto.lm2" "$work/src/crypto/"
cp "$pkg/tests/kx.lm2" "$work/src/modules/"
printf '%s\n' 'KxCheck.start\run()' > "$work/program.lm2"
printf '%s\n' 'recipe:' '    packages: modules crypto' '    product: "lmx.c"' '    checks:' > "$work/recipe.lm2"
(cd "$work" && "$tool" "$work/recipe.lm2" "$work/src" "$work/program.lm2" "$work/out")
. "$root/tools/lmx_dev/target_row.sh"
. "$root/tools/lmx_dev/packages.sh"
LMX_LIBRARIES=$root/third_party/lmx_c99_compact/vendor
flags=$work/out/lmx.build
[ -f "$flags" ] || flags=$tool.build
lmx_target "$flags" "${ATOMIC:-}"
packages_write "$pkg" crypto "$work/rows" || exit 2
packages_apply "$work/rows"
"${CC:-tcc}" $CFLAGS -std=c99 -o "$work/out/lmx" "$work/out/lmx.c" $LMX_CSOURCES $LIBS
"$work/out/lmx"
echo 'PASS crypto.sodium: nine crypto_kx bindings, seeded pair and both directions'
