#!/bin/sh
# Build one distributable executable from the seed Tool and the Mix documents.
set -eu
. "$(dirname "$0")/build_options.sh"
[ "$#" = 2 ] || { echo "usage: build.sh [--no-graphics] [--no-audio] TOOL OUT" >&2; exit 2; }
if command -v realpath >/dev/null; then
    tool=$(realpath "$1")
else
    # Older macOS releases have no realpath utility.
    tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
fi
root=$(cd "$(dirname "$0")/../../../.." && pwd)
here=$root/docs/com.mtk.map/lmx_commander/native
docs=$here/..
mkdir -p "$2"
out=$(cd "$2" && pwd)
dir=$(mktemp -d "$out/.commander.XXXXXXXX")
trap 'rm -rf "$dir"' EXIT
trap 'exit 1' INT TERM HUP
mkdir -p "$dir/src/modules" "$dir/product"
for name in document syntax tools playlist list shell terminal viewer; do
    cp "$docs/$name.lm2" "$dir/src/modules/"
done
cp "$docs/ports/vterm.lm2" "$dir/src/modules/"
# LMX_START selects Commander features. Both variants need the kernel
# graph, including the local build without the interpreter and network MCP.
profile=${LMX_START:-full}
case "$profile" in
    full)
        cp "$here/script.lm2" "$dir/src/modules/"
        generator=$root/lmx-dev/libraries/service/generator
        cp "$generator/model.lm2" "$dir/src/modules/service_model.lm2"
        cp "$generator/emit.lm2" "$dir/src/modules/service_emit.lm2" ;;
    compact) cp "$here/script_compact.lm2" "$dir/src/modules/script.lm2" ;;
    *) echo 'LMX_START must be full or compact' >&2; exit 2 ;;
esac
for name in window ide database db_editor agent directory console embedded sessions switcher marks tools_ui operations api actions_ui text find archive shared tree shared_file shared_search images live recovery documents revisions machine machine_term machine_batch; do
    cp "$here/$name.lm2" "$dir/src/modules/"
done
# The standalone Tables checks have their own program and sample files.
for name in sheet view changes workbook file; do
    cp "$here/tables/$name.lm2" "$dir/src/modules/tables_$name.lm2"
done
cp "$here"/table_*.lm2 "$dir/src/modules/"
# Share the byte-counted QR engine and range binding with the standalone test.
for name in qr link; do
    cp "$here/qr/$name.lm2" "$dir/src/modules/qr_$name.lm2"
done
cp "$here/panels/rename.lm2" "$here/panels/pages.lm2" "$here/panels/spectrum.lm2" "$here/panels/track.lm2" "$dir/src/modules/"
for source in "$here"/qr_*.lm2 "$here"/rename_*.lm2 "$here"/pdf_*.lm2 "$here"/audio_*.lm2 "$here"/gps_*.lm2 "$here"/extra_*.lm2; do
    if [ -f "$source" ]; then cp "$source" "$dir/src/modules/"; fi
done
for name in keyboard correction typo; do cp "$here/$name.lm2" "$dir/src/modules/"; done
# Select the playback port before translating. The terminal includes
# offline audio editing without a device or sound driver lookup.
sound=disabled
if [ "${LMX_NO_AUDIO:-0}" != 1 ] && { [ "${NC_SDL:-0}" = 1 ] || [ "${LMX_TEST_AUDIO:-0}" = 1 ]; }; then
    sound=enabled
fi
cat "$here/audio/$sound.lm2" >> "$dir/src/modules/tools_ui.lm2"
case $(uname -s) in
    MINGW*|MSYS*|CYGWIN*) host=win ;;
    Darwin) host=mac ;;
    *) host=linux ;;
esac
target=${TARGET:-$host}
if [ "$target" = mac ]; then CC=${CC:-clang}; fi
suffix=
port=$here
case $target in
    win)
        sh "$here/win/assemble.sh" "$dir/src/modules"
        suffix=.exe
        port=$here/win ;;
    "$host") ;;
    *) echo "unsupported target $target on $host" >&2; exit 2 ;;
esac
cat "$here/ssh.lm2" >> "$dir/src/modules/sessions.lm2"
cat "$here/ssh_ui.lm2" >> "$dir/src/modules/window.lm2"
if [ "${NC_SDL:-0}" != 1 ]; then sh "$here/terminal_nav.sh" "$dir/src/modules"; fi
if [ "${NC_SDL:-0}" = 1 ]; then
    sh "$here/gui/assemble.sh" "$dir/src/modules"
elif [ "${LMX_NO_AUDIO:-0}" = 1 ]; then
    # Keep the noaudio marker in the graph when repacking the terminal.
    sed "s/Audio playback requires the window edition/$silent_window_note/" \
        "$dir/src/modules/window.lm2" > "$dir/src/modules/window.new"
    mv "$dir/src/modules/window.new" "$dir/src/modules/window.lm2"
fi
# Keep the original UTF-8 bytes. The LMX Reader interprets these on startup.
for name in layout menus example calculator; do
    printf 'static unsigned char nc_%s_doc[] = {\n' "$name"
    asset="$docs/$name.lmx"
    if [ "$name" = calculator ]; then asset="$here/calculator.lmx"; fi
    if [ "$name" = menus ] && [ "${NC_SDL:-0}" != 1 ]; then
        # A terminal has no pixel surface. Omit the whole window-only item.
        awk '
            /^            item:$/ { if (row && !skip) printf "%s", row; row=$0 ORS; skip=0; next }
            /^                key: "(PAINT|MATH|TERMPANE)"$/ { skip=1 }
            /^    item:$/ { if (row && !skip) printf "%s", row; row=""; skip=0 }
            { if (row) row=row $0 ORS; else print }
            END { if (row && !skip) printf "%s", row }
        ' "$asset" > "$dir/menus.lmx"
        asset="$dir/menus.lmx"
    fi
    od -An -v -tu1 "$asset" | awk '{for(i=1;i<=NF;i++)printf "%s,",$i;print ""}'
    echo '0};'
done >"$dir/assets.h"
sh "$root/tools/lmx_dev/about.sh" "$dir/lmx_about.h"
lib=$root/lmx-dev/libraries
app=$root/docs/com.mtk.map/http/app
sh "$lib/mcp/actions/stage.sh" "$dir/src/modules"
cp "$app/http.lm2" "$dir/src/modules/"
for pkg in door mcp db crypto; do
    mkdir "$dir/src/$pkg"
    cp "$lib/$pkg/$pkg.lm2" "$dir/src/$pkg/"
done
mkdir "$dir/src/install"
# Tool 225 records a secondary package include under a synthetic file name.
# Stage a single package input so the catalogue can verify every source path.
{
    cat "$lib/install/transport.lm2"
    sed -e '/^include: "transport.lm2"$/d' -e 's/transport\.transport\\fetch/transport\\fetch/g' "$lib/install/install.lm2"
} >"$dir/src/install/install.lm2"
sh "$lib/install/embed.sh" "$dir/install_list.h" "${INSTALL_LIST:-$lib/install/modules.v2.lmx}" "${INSTALL_PUB:-$lib/install/modules.v2.pub}"
LMX_CHAT=1 CC="${CC:-tcc}" TARGET="$target" sh "$lib/install/https/build.sh" "$dir/https"
case $target in
    linux|mac) with_db=${LMX_DB_CLIENTS:-1} ;;
    *) with_db=${LMX_DB_CLIENTS:-0} ;;
esac
case $with_db in
    1)
        if [ "$target" = win ]; then
            export LMX_DB_TARGET=win
        fi
        cp "$lib/db/clients/check.lm2" "$here/db_command.lm2" "$dir/src/modules/"
        printf '%s\n' 'NcDbCommand.app\run()' > "$dir/src/program.lm2" ;;
    0) printf '%s\n' 'NcWindow.app\run()' > "$dir/src/program.lm2" ;;
    *) echo 'LMX_DB_CLIENTS must be 0 or 1' >&2; exit 2 ;;
esac
printf '%s\n' 'recipe:' '    start: full' '    packages: modules door mcp db crypto install' '    product: "lmx.c"' \
    '    catalogue: "lmx.rows"' '    checks:' > "$dir/src/recipe.lm2"
"$tool" "$dir/src/recipe.lm2" "$dir/src" "$dir/src/program.lm2" "$dir/product"
. "$root/tools/lmx_dev/target_row.sh"
if [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
    export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
fi
row=$(dirname "$tool")/lmx.build
if [ "$target" = win ] && [ "$host" != win ]; then
    # The shared selector looks at uname. Give it only the win row when
    # compiling a PE target with a Linux or macOS host Tool.
    grep -q '^win\.switches=' "$row" || { echo "missing win row in $row" >&2; exit 2; }
    sed -n 's/^win\./default./p' "$row" > "$dir/cross.build"
    row=$dir/cross.build
fi
lmx_target "$row" "${ATOMIC:-}"
if [ "${NC_SDL:-0}" != 1 ]; then CFLAGS="$CFLAGS -DNC_TERM_KEYBOARD"; fi
case $target in
    mac) CFLAGS="$CFLAGS -D_DARWIN_C_SOURCE -I$here/mac" ;;
    linux) if [ "$sound" = enabled ]; then LIBS="-ldl $LIBS"; fi ;;
    # TinyCC's Windows assert.h has a single inclusion guard. Select
    # SQLite's release assertions before the HTTP headers include it.
    win) CFLAGS="$CFLAGS -DNDEBUG" ;;
esac
if [ "${LMX_COMPARE_FRAME:-0}" = 1 ]; then CFLAGS="$CFLAGS -DNC_COMPARE"; fi
vendor=$root/third_party/lmx_c99_compact/vendor
. "$root/tools/lmx_dev/packages.sh"
LMX_LIBRARIES=$vendor
packages_machine() { printf '%s' "$target"; }
packages_write "$app" http "$dir/rows" || exit 2
for pkg in db crypto install; do
    packages_write "$lib/$pkg" "$pkg" "$dir/rows" || exit 2
done
CFLAGS="$CFLAGS -I$lib/db"
if [ "$with_db" = 1 ]; then CFLAGS="$CFLAGS -DLMX_NAV_SERVERS"; fi
LMX_CSOURCES=
if [ "$target" = mac ]; then LMX_CSOURCES="$here/mac/strchrnul.c"; fi
sh "$app/prepare.sh" "$LMX_LIBRARIES" "$dir/prepared/dyad" "$dir/rows" || exit 2
packages_apply "$dir/rows" "$dir/product/lmx.c" || exit 2
# The navigator calls SQLite from C even if no interpreted db.sqlite
# method was emitted in the reduced application. Use the same bundled implementation.
if [ "$profile" = compact ] && ! grep -Fq '#include <lmx_sqlite3.c>' "$dir/product/lmx.c"; then
    LMX_CSOURCES="$LMX_CSOURCES $vendor/sqlite3/lmx_sqlite3.c"
fi
# Keep vendor warnings separate from the generated product's strict flags.
vf=
for flag in $CFLAGS; do [ "$flag" = -Werror ] || vf="$vf $flag"; done
sh "$here/ssh_build.sh" "$vendor" "$dir/ssh" "$target" "$lib/install/https"
CC="${CC:-tcc}" sh "$here/tables/build.sh" "$vendor" "$dir/tables" "$target"
CFLAGS="$CFLAGS -I$dir/ssh/include -I$vendor/sqlite3 -I$vendor/mbedtls/include -I$vendor/curl/include -I$lib/install/https -DLIBSSH2_STATIC"
CFLAGS="$CFLAGS -I$here/tables -I$vendor/xlsxio/include -DBUILD_XLSXIO_STATIC"
objects=$(echo "$dir"/ssh/*.o "$dir"/tables/*.o)
# dr_libs and the processing-only miniaudio configuration are private
# to this unit. Playback builds share the player's device implementation.
sound_flags=-DMA_NO_RUNTIME_LINKING
if [ "${LMX_NO_AUDIO:-0}" = 1 ]; then sound_flags=-DNC_NO_AUDIO; fi
if [ "$sound" = enabled ]; then sound_flags="-I$vendor/miniaudio -DNC_AUDIO"; fi
if [ "${LMX_TEST_AUDIO:-0}" = 1 ]; then sound_flags="$sound_flags -DLMX_TEST_AUDIO"; fi
"${CC:-tcc}" $vf $sound_flags -std=c99 -I"$vendor/miniaudio" -I"$vendor/dr_libs" \
    -c "$here/audio_edit/port_audio_edit.c" -o "$dir/audio_edit.o"
objects="$objects $dir/audio_edit.o"
kfft=$vendor/kissfft
CFLAGS="$CFLAGS $sound_flags -I$kfft -Dkiss_fft_scalar=double"
for name in kiss_fft kiss_fftr; do
    "${CC:-tcc}" $vf -std=c99 -Dkiss_fft_scalar=double -c "$kfft/$name.c" -o "$dir/$name.o"
    objects="$objects $dir/$name.o"
done
# GPS uses the Expat linked with the sheet reader and WGS 84 geodesics.
earth=$vendor/geodesic/src
CFLAGS="$CFLAGS -I$here/panels -I$earth -I$vendor/expat/lib -DXML_STATIC"
"${CC:-tcc}" $vf -std=c99 -c "$earth/geodesic.c" -o "$dir/geodesic.o"
objects="$objects $dir/geodesic.o"
CFLAGS="$CFLAGS -I$vendor/xxhash -I$vendor/md4c/src -I$vendor/jsmn"
LMX_CSOURCES="$LMX_CSOURCES $vendor/xxhash/xxhash.c $vendor/md4c/src/md4c.c"
photo_flags=
if [ "${NC_SDL:-0}" != 1 ] && [ -z "${NC_MIRROR_RUNTIME:-}" ]; then
    photo_flags=-DNC_IMAGE_TERMINAL
else
    CFLAGS="$CFLAGS -DNC_PHOTO_WEBP"
fi
for unit in port_photo port_photo_job; do
    "${CC:-tcc}" $vf -std=c99 -I"$vendor/stb" $photo_flags -c "$here/photo/$unit.c" -o "$dir/$unit.o"
    objects="$objects $dir/$unit.o"
done
qr=$vendor/qrcodegen/c
scan=$vendor/quirc/lib
CFLAGS="$CFLAGS -I$qr -I$scan"
LMX_CSOURCES="$LMX_CSOURCES $qr/qrcodegen.c $scan/quirc.c $scan/identify.c $scan/decode.c $scan/version_db.c"
# SDL and its mirror already link nc_image. Only terminal builds link
# the same memory-only TIFF/PDFio and QR image ports into the executable.
if [ "${NC_SDL:-0}" != 1 ] && [ -z "${NC_MIRROR_RUNTIME:-}" ]; then
    CC="${CC:-tcc}" sh "$here/pdf/build.sh" "$vendor" "$dir/pdf" "$target"
    objects="$objects $(echo "$dir"/pdf/*.o)"
    if [ "$target" = win ]; then LIBS="-ladvapi32 $LIBS"; fi
fi
i=0
for source in $LMX_CSOURCES "$lib/db/page.c" "$lib/db/navigator.c" "$lib/db/rows.c" "$lib/db/transfer.c"; do
    # Names such as utils.c need not be unique across packages.
    i=$((i+1))
    obj=$dir/$i.o
    ${CC:-tcc} $vf -std=c99 -c -o "$obj" "$source"
    objects="$objects $obj"
done
vt=$vendor/libvterm
vt_sources="$vt/src/*.c"
if [ "$target" = win ] && "${CC:-tcc}" -dM -E -x c - </dev/null 2>/dev/null | grep -q '^#define __MINGW64__ '; then
    # The vendor's ELF visibility attributes have no effect on PE.
    for source in $vt_sources; do
        i=$((i+1))
        obj=$dir/$i.o
        "${CC:-tcc}" $vf -Wno-attributes -std=c99 -I"$vt/include" -c -o "$obj" "$source"
        objects="$objects $obj"
    done
    vt_sources=
fi
# The terminal PDF port already includes tdef. The GUI image library keeps it private.
if [ -z "$photo_flags" ]; then objects="$objects $vendor/miniz/miniz_tdef.c"; fi
# Replace only miniz's private Windows path helpers in the temporary copy.
# Keep the full reader/writer API, including file and caller-owned streams.
zip_source=$vendor/miniz/miniz_zip.c
if [ "$target" = win ]; then
    sed '/^static FILE [*]mz_freopen(/,/^#ifndef MINIZ_NO_TIME/c\
#include <port_zip_io.h>\
#ifndef MINIZ_NO_TIME' "$zip_source" > "$dir/miniz_zip.c"
    grep -qx '#include <port_zip_io.h>' "$dir/miniz_zip.c" || { echo 'Check miniz Windows path helpers' >&2; exit 2; }
    zip_source=$dir/miniz_zip.c
fi
entry=$dir/product/lmx.c
set --
if [ "${NC_SDL:-0}" = 1 ]; then
    . "$here/gui/link.sh"
    if [ "$target" = linux ] && { [ "${NC_SDL_CHECK:-0}" != 1 ] || [ "${LMX_BUNDLED_MUSL:-0}" = 1 ]; }; then
        entry=$here/gui/launch.c
    fi
elif [ -n "${NC_MIRROR_RUNTIME:-}" ]; then
    [ "$target" = linux ] || { echo 'the SDL mirror test requires Linux' >&2; exit 2; }
    runtime=$(cd "$NC_MIRROR_RUNTIME" && pwd)
    CFLAGS="$CFLAGS -DNC_COMPARE -DNC_MIRROR -I$vendor/sdl3/include"
    set -- "$here/tests/sdl_mirror.c" "-L$runtime" -lSDL3 -lncfont -lnc_image "-Wl,-rpath=$runtime"
fi
${CC:-tcc} $CFLAGS -I"$port" -I"$vt/include" -std=c99 -DDECNUMDIGITS=34 \
    -I"$vendor/decnumber" \
    -I"$vendor/cjson" "$vendor/cjson/cJSON.c" \
    -I"$vendor/miniz" \
    -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES \
    "$vendor/miniz/miniz.c" "$vendor/miniz/miniz_tinfl.c" "$zip_source" \
    "$vendor/decnumber/decNumber.c" "$vendor/decnumber/decContext.c" \
    -I"$dir" -I"$dir/https" -I"$here" -o "$dir/lmx_commander$suffix" "$entry" $objects $vt_sources "$@" $(cat "$dir/https/libs") $LIBS
sh "$root/docs/com.mtk.map/http/network/kit/catalogue.sh" "$tool" "$dir/product" "$out/lmx.sqlite"
mv -f "$dir/build.sqlite" "$out/lmx_commander.sqlite"
mv -f "$dir/product/lmx.lmx" "$out/lmx_commander.lmx"
mv -f "$dir/lmx_commander$suffix" "$out/lmx_commander$suffix"
echo "built $out/lmx_commander$suffix"
