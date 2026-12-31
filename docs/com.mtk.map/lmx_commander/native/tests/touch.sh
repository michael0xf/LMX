#!/bin/sh
# Exercise the same NcConsole fragment as gui/assemble.sh, without SDL or a display.
set -eu
[ "$#" = 1 ] || { echo 'usage: sh tests/touch.sh HOST_TOOL' >&2; exit 2; }
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
here=$(cd "$(dirname "$0")" && pwd -P)
. "$here/../../../../../tools/lmx_dev/target_row.sh"
lmx_target "$tool.build" "${ATOMIC:-}"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
mkdir -p "$work/src/modules" "$work/bin"
{
    echo 'NcConsole:'
    cat "$here/../touch.lm2"
} > "$work/src/modules/touch.lm2"
cp "$here/touch.lm2" "$work/src/modules/check.lm2"
printf '%s\n' 'recipe:' '    packages: modules' '    product: "lmx.c"' '    checks:' > "$work/recipe.lm2"
printf '%s\n' 'TouchCheck.start\run()' > "$work/program.lm2"
"$tool" "$work/recipe.lm2" "$work/src" "$work/program.lm2" "$work/bin"
"${CC:-cc}" $CFLAGS -std=c99 "$work/bin/lmx.c" $LIBS -o "$work/bin/lmx"
"$work/bin/lmx"
