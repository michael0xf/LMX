#!/bin/sh
# Usage: sh check_cursor.sh TOOL NEW_OUTPUT_DIRECTORY
set -eu
[ "$#" = 2 ] || { echo "check_cursor.sh TOOL OUT" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
src=$(cd "$here/../.." && pwd)
root=$(cd "$src/../.." && pwd)
tool=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
[ ! -e "$2" ] || { echo "Output directory exists: $2" >&2; exit 2; }
mkdir -p "$2/src/modules" "$2/out"
out=$(cd "$2" && pwd)
sh "$src/src/native/bind.sh" "$out/src/modules"
cp "$here/check_cursor.lm2" "$out/src/modules/"
echo 'MapProbe.run()' > "$out/program.lm2"
cd "$out"
"$tool" "$here/../app/check/recipe.lm2" "$out/src" "$out/program.lm2" "$out/out"
. "$root/tools/lmx_dev/target_row.sh"
lmx_target "$(dirname "$tool")/lmx.build" "${ATOMIC:-}"
compiler=${CC:-tcc}
$compiler $CFLAGS -O0 -o "$out/out/lmx" "$out/out/lmx.c" $LIBS
"$out/out/lmx"
echo "Mix owner, pages and cursors OK"
