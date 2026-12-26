#!/bin/sh
# Exercise the document-independent opening index. Keep the exact methods
# from anchors.lmx and leave tag construction and cursor traversal to Mix.
set -eu
[ "$#" -eq 1 ] || { echo "usage: sh check_marks.sh TOOL" >&2; exit 2; }
tool=$(realpath "$1")
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
mkdir -p "$work/src/examples" "$work/out"
awk '
    /^MapActiveMarkModel:|^MapMarkBucket:/ { take = 1 }
    /^MapMarkScanModel:|^MapMarkClose:/ { take = 0 }
    take { print }
' "$here/../../src/anchors.lmx" > "$work/src/examples/index.lm2"
cat "$here/mark_index.lm2" >> "$work/src/examples/index.lm2"
printf '%s\n' 'MixMarkIndex\check()' > "$work/program.lm2"
printf '%s\n' 'recipe:' '    program: examples' '    product: "lmx.c"' '    checks:' > "$work/recipe.lm2"
"$tool" "$work/recipe.lm2" "$work/src" "$work/program.lm2" "$work/out"
. "$root/tools/lmx_dev/target_row.sh"
flags=$work/out/lmx.build
if [ ! -f "$flags" ]; then flags=$tool.build; fi
lmx_target "$flags" "${ATOMIC:-}"
compiler=${CC:-tcc}
"$compiler" $CFLAGS -std=c99 -o "$work/out/lmx" "$work/out/lmx.c" $LIBS
"$work/out/lmx"
echo 'PASS Mix index of 100 open marks, explicit pairs, named and bare closes, crossing links'
