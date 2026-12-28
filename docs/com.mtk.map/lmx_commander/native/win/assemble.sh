#!/bin/sh
# Compose the target-specific parts before invoking Tool. The L2 reader,
# renderer, command dispatch, history, vterm and API grammar stay shared.
set -eu
here=$(cd "$(dirname "$0")/.." && pwd)
win=$here/win
modules=$1
cd "$here"
{
    echo 'include: "<port_console.h>"'
    echo 'include: "<port_frame.h>"'
    sed -n '/^NcConsole:$/,/^    device:$/p' console.lm2
    echo '        return: int'
    cat "$win/device.lm2"
    sed -n '/^        pixelsX:$/,/^    poll:$/ { /^    poll:$/!p; }' console.lm2
    cat "$win/event.lm2"
} > "$modules/console.lm2"
if [ "${2:-}" = player ]; then
    set -- console tools_ui
else
    {
        cat "$win/endpoint.lm2"
        sed -n '/^NcApi:$/,$p' api.lm2
    } > "$modules/api.lm2"
    {
        sed -n '/^include: "<stdio.h>"$/,/^    ---$/p' sessions.lm2
        cat "$win/child.lm2"
        sed -n '/^    slots:$/,$p' sessions.lm2
    } > "$modules/sessions.lm2"
    {
        echo 'include: "<cJSON.h>"'
        sed -n '/^NcShared:$/,/^    ---$/p' shared.lm2
        cat "$win/shared_child.lm2"
        sed -n '/^    view:$/,$p' shared.lm2
    } > "$modules/shared.lm2"
    set -- agent api archive console directory operations shared text tools_ui tree shared_file shared_search images live recovery documents revisions window machine machine_term machine_batch
    for source in "$modules"/table_*.lm2 "$modules"/qr_*.lm2 "$modules"/rename_*.lm2 "$modules"/pdf_*.lm2 "$modules"/audio_*.lm2 "$modules"/gps_*.lm2 "$modules"/extra_*.lm2; do
        [ -f "$source" ] || continue
        unit=${source##*/}
        set -- "$@" "${unit%.lm2}"
    done
fi

# A Unicode scalar fits in wchar_t on POSIX. The Windows CRT uses 16 bits.
# Select the Win32 conversions for the same L2 glyph and search code.
for unit do
    target=$modules/$unit.lm2
    sed -e 's/c\.getenv(/c.nc_win_env(/g' \
        -e '/^include: "<unistd.h>"$/d' -e '/^include: "<port_linux.h>"$/d' \
        -e 's/c\.wchar_t/c.NcRune/g' -e 's/c\.mbrtowc/c.nc_decode/g' \
        -e 's/c\.wcrtomb/c.nc_encode/g' -e 's/c\.wcwidth/c.nc_width/g' \
        -e 's/c\.towlower/c.nc_lower/g' -e 's/c\.towupper/c.nc_upper/g' \
        "$target" > "$target.new"
    mv "$target.new" "$target"
done
