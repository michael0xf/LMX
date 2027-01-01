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
# Supply screen geometry, page data and the number of wrapped terminal lines.
cp "$here/columns.lm2" "$work/src/modules/check.lm2"
sed '/^    box:$/,$d' "$here/../extra_columns.lm2" > "$work/src/modules/layout.lm2"
{
    echo 'NcFileList:'
    printf '%s\n' '    view:' '        p :@NcWindow.Page' '        return: int'
    sed -n '/^        columns:$/,/^        inset:$/ { /^        inset:$/!p; }' "$here/../extra_file_list.lm2"
    sed -n '/^    label:$/,/^        flow:$/p' "$here/../extra_file_list.lm2"
    echo '            return: 1 + (index % 3 = 1)'
    sed -n '/^    card:$/,/^    overflow:$/ { /^    overflow:$/!p; }
            /^    extent:$/,/^    motion:$/ { /^    motion:$/!p; }
            /^    position:$/,/^    icon:$/ { /^    icon:$/!p; }' "$here/../extra_file_list.lm2"
} > "$work/src/modules/files.lm2"
printf '%s\n' 'recipe:' '    packages: modules' '    product: "lmx.c"' '    checks:' > "$work/recipe.lm2"
printf '%s\n' 'ColumnCheck.start\run()' > "$work/program.lm2"
"$tool" "$work/recipe.lm2" "$work/src" "$work/program.lm2" "$work/bin"
# The standalone module has no port_frame.h. Exercise both values it
# supplies for terminal and GUI, including the graphical width limit.
for graphics in 0 1; do
    "${CC:-cc}" $CFLAGS -std=c99 -Dnc_app_graphics="$graphics" "$work/bin/lmx.c" $LIBS -o "$work/bin/lmx"
    "$work/bin/lmx"
done
