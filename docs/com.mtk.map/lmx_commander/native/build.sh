#!/bin/sh
# Build one distributable executable from the seed Tool and the Mix documents.
set -eu
[ "$#" = 2 ] || { echo "usage: build.sh TOOL OUT" >&2; exit 2; }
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
mkdir -p "$dir/src/modules" "$dir/bin"
for name in document syntax tools playlist list shell terminal viewer; do
    cp "$docs/$name.lm2" "$dir/src/modules/"
done
cp "$docs/ports/vterm.lm2" "$dir/src/modules/"
for name in window directory console embedded sessions switcher marks tools_ui operations api text find archive shared tree shared_file shared_search images live recovery documents revisions machine machine_term machine_batch; do
    cp "$here/$name.lm2" "$dir/src/modules/"
done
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
if [ "${NC_SDL:-0}" = 1 ]; then sh "$here/gui/assemble.sh" "$dir/src/modules"; fi
# Keep the original UTF-8 bytes. The LMX Reader interprets these on startup.
for name in layout menus example; do
    printf 'static unsigned char nc_%s_doc[] = {\n' "$name"
    od -An -v -tu1 "$docs/$name.lmx" | awk '{for(i=1;i<=NF;i++)printf "%s,",$i;print ""}'
    echo '0};'
done >"$dir/assets.h"
printf '%s\n' 'NcWindow.app\run()' > "$dir/program.lm2"
"$tool" "$docs/../validation/native/recipe.lm2" "$dir/src" "$dir/program.lm2" "$dir/bin"
. "$root/tools/lmx_dev/target_row.sh"
if [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
    ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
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
case $target in
    mac) CFLAGS="$CFLAGS -D_DARWIN_C_SOURCE -I$here/mac" ;;
    linux) LIBS="-ldl $LIBS" ;;
esac
if [ "${LMX_COMPARE_FRAME:-0}" = 1 ]; then CFLAGS="$CFLAGS -DNC_COMPARE"; fi
vendor=$root/third_party/lmx_c99_compact/vendor
vt=$vendor/libvterm
set --
if [ "${NC_SDL:-0}" = 1 ]; then
    . "$here/gui/link.sh"
elif [ -n "${NC_MIRROR_RUNTIME:-}" ]; then
    [ "$target" = linux ] || { echo 'the SDL mirror test requires Linux' >&2; exit 2; }
    runtime=$(cd "$NC_MIRROR_RUNTIME" && pwd)
    CFLAGS="$CFLAGS -DNC_COMPARE -DNC_MIRROR -I$vendor/sdl3/include"
    set -- "$here/tests/sdl_mirror.c" "-L$runtime" -lSDL3 -lncfont -lnc_image "-Wl,-rpath=$runtime"
fi
audio=
if [ "${LMX_TEST_AUDIO:-0}" = 1 ]; then audio=-DLMX_TEST_AUDIO; fi
${CC:-tcc} $CFLAGS -I"$port" -I"$vt/include" -std=c99 $audio -DDECNUMDIGITS=34 \
    -I"$vendor/miniaudio" -I"$vendor/decnumber" \
    -I"$vendor/cjson" "$vendor/cjson/cJSON.c" \
    -I"$vendor/miniz" -I"$root/docs/core_catalog/examples" \
    -DMINIZ_NO_DEFLATE_APIS -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES \
    "$vendor/miniz/miniz.c" "$vendor/miniz/miniz_tinfl.c" "$vendor/miniz/miniz_zip.c" \
    "$vendor/decnumber/decNumber.c" "$vendor/decnumber/decContext.c" \
    -I"$dir" -I"$here" -o "$dir/lmx_commander$suffix" "$dir/bin/lmx.c" "$vt/src/"*.c "$@" $LIBS
mv -f "$dir/bin/lmx.lmx" "$out/lmx_commander.lmx"
mv -f "$dir/lmx_commander$suffix" "$out/lmx_commander$suffix"
echo "built $out/lmx_commander$suffix"
