#!/bin/sh
# Use the package form for access to the L2 codec and a second arena.
set -eu
[ "$#" -eq 1 ] || { echo "usage: sh check_storage.sh TOOL" >&2; exit 2; }
tool=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
mkdir -p "$work/src/modules" "$work/out"
for name in contracts collections bytes placement storage cursor values dictionary \
    tags scope anchors persistence_marks api io factory bunch_metadata concurrency transfer; do
    cat "$here/../../src/$name.lmx"
    printf '\n'
done >"$work/src/modules/mix.lm2"
cp "$here/storage_codec.lm2" "$work/src/modules/"
printf '%s\n' 'MixStorageCodec.start\run()' > "$work/program.lm2"
"$tool" "$here/recipe.lm2" "$work/src" "$work/program.lm2" "$work/out"
. "$root/tools/lmx_dev/target_row.sh"
flags=$work/out/lmx.build
if [ ! -f "$flags" ]; then flags=$tool.build; fi
lmx_target "$flags" "${ATOMIC:-}"
compiler=${CC:-tcc}
"$compiler" $CFLAGS -std=c99 -o "$work/out/lmx" "$work/out/lmx.c" $LIBS
"$work/out/lmx"
echo 'PASS Mix cut rows in a fresh arena: header, scope, tag, paired anchors, no sender sentinel'
echo 'PASS 100 seeded intervals on both sides of cuts, paired marks and byte-exact readback'
