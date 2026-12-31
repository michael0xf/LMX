#!/bin/sh
# Run the production layout, paging and hit tests without a display.
set -eu
test "$#" = 1 || exit 2
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
here=$(cd "$(dirname "$0")" && pwd -P)
. "$here/../../../../../tools/lmx_dev/target_row.sh"
lmx_target "$tool.build" "${ATOMIC:-}"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
mkdir -p "$work/src/modules" "$work/bin"
# The fixture substitutes only screen geometry, page data and card heights.
cp "$here/columns.lm2" "$work/src/modules/check.lm2"
sed '/^    box:$/,$d' "$here/../extra_columns.lm2" > "$work/src/modules/layout.lm2"
{
    echo 'NcFileList:'
    printf '%s\n' '    view:' '        p :@NcWindow.Page' '        return: int'
    sed -n '/^        columns:$/,/^        inset:$/ { /^        inset:$/!p; }' "$here/../extra_file_list.lm2"
    printf '%s\n' '    card:' '        p :@NcWindow.Page' '        index :int' \
        '        return: int' '        height:' '            return: 1 + (index % 3 = 1)'
    sed -n '/^    extent:$/,/^    motion:$/ { /^    motion:$/!p; }
            /^    position:$/,/^    icon:$/ { /^    icon:$/!p; }' "$here/../extra_file_list.lm2"
} > "$work/src/modules/files.lm2"
printf '%s\n' 'recipe:' '    packages: modules' '    product: "lmx.c"' '    checks:' > "$work/recipe.lm2"
printf '%s\n' 'ColumnCheck.start\run()' > "$work/program.lm2"
"$tool" "$work/recipe.lm2" "$work/src" "$work/program.lm2" "$work/bin"
"${CC:-cc}" $CFLAGS -std=c99 "$work/bin/lmx.c" $LIBS -o "$work/bin/lmx"
"$work/bin/lmx"
