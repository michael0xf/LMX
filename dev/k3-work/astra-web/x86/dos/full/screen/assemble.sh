#!/bin/sh
# Use this after terminal_nav.sh. Keep its cursor hook and all of the
# ordinary Commander document, editor and keyboard logic.
set -eu
[ "$#" = 1 ] || { echo 'usage: assemble.sh MODULES' >&2; exit 2; }
src=$(cd "$1" && pwd)
native=$(cd "$(dirname "$0")/../../../../../../../docs/com.mtk.map/lmx_commander/native" && pwd)
console=$src/console.lm2
grep -Fq 'NcNav\screenEnd\finish(row col)' "$console" ||
    { echo 'Run terminal_nav.sh before the DOS screen adapter' >&2; exit 1; }
{
    echo 'include: "<port_console.h>"'
    echo 'include: "<port_frame.h>"'
    sed -n '/^NcConsole:$/,/^    device:$/p' "$console"
    echo '        return: int'
    cat "$native/win/device.lm2"
    sed -n '/^        pixelsX:$/,/^    poll:$/ { /^    poll:$/!p; }' "$console"
    cat "$native/win/event.lm2"
} > "$console.new"
mv "$console.new" "$console"
# Reuse L2 image navigation, painting and the editable Math examples.
gui=$native/gui
cp "$gui/paint.lm2" "$gui/math.lm2" "$gui/plot.lm2" "$src/"
awk -v studio=1 -f "$gui/picture.awk" "$src/extra_studio.lm2" > "$src/studio.new"
mv "$src/studio.new" "$src/extra_studio.lm2"
awk -f "$gui/picture.awk" "$src/window.lm2" > "$src/window.new"
cat "$gui/picture.lm2" >> "$src/window.new"
mv "$src/window.new" "$src/window.lm2"
sh "$gui/math_prebuild.sh" "$src"
sh "$(dirname "$0")/render.sh" "$src/../.."
sh "$(dirname "$0")/audio/assemble.sh" "$src" "$native"
for source in "$src"/*.lm2; do
    sed -e 's/include: "<port_linux.h>"/include: "<port_console.h>"/g' \
        -e 's/c\.wchar_t/c.NcRune/g' \
        -e 's/c\.mbrtowc/c.nc_decode/g' -e 's/c\.wcrtomb/c.nc_encode/g' \
        -e 's/c\.wcwidth/c.nc_width/g' -e 's/c\.towlower/c.nc_lower/g' \
        -e 's/c\.towupper/c.nc_upper/g' -e 's/c\.nc_frame_finish(/c.nc_dos_finish(/g' \
        "$source" > "$source.new"
    mv "$source.new" "$source"
done
