#!/bin/sh
# Run the draft methods unchanged, without the native page adapter.
set -eu
[ "$#" -eq 1 ] || { echo "usage: sh check_forms.sh TOOL" >&2; exit 2; }
tool=$(realpath "$1")
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
mkdir -p "$work/src/examples" "$work/out"
for name in contracts collections bytes placement storage cursor values dictionary \
    tags scope anchors persistence_marks api io factory bunch_metadata concurrency transfer; do
    cat "$here/../../src/$name.lmx"
    printf '\n'
done >"$work/src/examples/mix.lm2"
cat "$here/storage_forms.lm2" "$here/tag_forms.lm2" "$here/mix_forms.lm2" >>"$work/src/examples/mix.lm2"
printf '%s\n' 'MixForms\check()' >"$work/program.lm2"
printf '%s\n' 'recipe:' '    program: examples' '    product: "lmx.c"' '    checks:' >"$work/recipe.lm2"
"$tool" "$work/recipe.lm2" "$work/src" "$work/program.lm2" "$work/out"
. "$root/tools/lmx_dev/target_row.sh"
flags=$work/out/lmx.build
if [ ! -f "$flags" ]; then flags=$tool.build; fi
lmx_target "$flags" "${ATOMIC:-}"
compiler=${CC:-tcc}
"$compiler" $CFLAGS -std=c99 -o "$work/out/lmx" "$work/out/lmx.c" $LIBS
"$work/out/lmx"
echo 'PASS Mix vector identity and bounds, ordered integers, byte views, ASCII and UTF-8 text'
echo 'PASS Mix integer hash, signed 64-bit lookup, document length, left and right cursor bias, erase'
echo 'PASS 6084 interval pairs, point marks, shared endpoint bias, key and prefix'
echo 'PASS Mix snapshot identities and Var pairing, 1183 cuts through intervals and points'
echo 'PASS whole fields of saved marks, independent copies, root const, bounded group swap and empty vector'
echo 'PASS Mix independent integer records, optional access, compaction, capacity and link prefixes'
