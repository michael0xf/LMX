#!/bin/sh
# Real kernel codec, GraphWalk and the same page and cursor profile as HTTP.
set -eu
[ "$#" -eq 1 ] || { echo "usage: sh check_text.sh TOOL" >&2; exit 2; }
tool=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
here=$(cd "$(dirname "$0")" && pwd)
map=$(cd "$here/../.." && pwd)
root=$(cd "$map/../.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
mkdir -p "$work/src/modules" "$work/out"
sh "$map/src/native/bind.sh" "$work/src/modules"
cp "$map/p0/native/text.lm2" "$map/p0/native/cursor_text.lm2" "$here/marked_text.lm2" "$work/src/modules/"
printf '%s\n' 'MixCodecCheck.start\run()' > "$work/program.lm2"
"$tool" "$here/recipe.lm2" "$work/src" "$work/program.lm2" "$work/out"
. "$root/tools/lmx_dev/target_row.sh"
flags=$work/out/lmx.build
if [ ! -f "$flags" ]; then flags=$tool.build; fi
lmx_target "$flags" "${ATOMIC:-}"
compiler=${CC:-tcc}
"$compiler" $CFLAGS -std=c99 -o "$work/out/lmx" "$work/out/lmx.c" $LIBS
"$work/out/lmx"
echo 'PASS Mix text: live cursors, mark order, nested and string slots, UTF-8, CRLF, shared Item'
