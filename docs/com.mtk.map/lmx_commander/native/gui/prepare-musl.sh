#!/bin/sh
# Stage the complete set of musl libraries accepted by kit/runtime.sh.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
. "$here/../build_options.sh"
require_graphics
[ "$#" = 1 ] || { echo "usage: sh gui/prepare-musl.sh SDL_RUNTIME" >&2; exit 2; }
[ "$(uname -sm)" = "Linux x86_64" ] || { echo "Linux x86-64 required" >&2; exit 2; }
export LC_ALL=C
cc=${MUSL_CC:-musl-gcc}
loader=${MUSL_LOADER:-/lib/ld-musl-x86_64.so.1}
[ "$loader" = bundled ] || [ -x "$loader" ] || { echo "Set MUSL_LOADER to bundled or the musl interpreter for x86-64." >&2; exit 2; }
mkdir -p "$1"
out=$(cd "$1" && pwd)
[ -z "$(ls -A "$out")" ] || { echo "$out must be empty" >&2; exit 2; }
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM

python3 "$here/musl_runtime.py" "$work"
rt=$work/runtime
inc=$work/include
# Use the same verified Alpine libc as the private runtime when requested.
if [ "$loader" = bundled ]; then loader=$work/libc.so; fi
# Keep Fontconfig, shaping and desktop font selection. An explicitly
# provided face covers desktops without a usable monospace font.
set --
if [ -n "${NC_FONT_TTF:-}" ]; then
    sh "$here/embed_font.sh" "$NC_FONT_TTF" "$work/nc_font_ttf.inc"
    set -- -DNC_FONT_FALLBACK_TTF -I"$work"
fi
"$cc" "$@" -std=c99 -Os -fPIC -shared -Wl,-z,defs -Wl,-soname,libncfont.so \
    -I"$inc" -I"$inc/freetype2" -I"$inc/harfbuzz" "$here/font_linux.c" \
    -L"$rt" -L"$work" -l:libfontconfig.so.1 -l:libfreetype.so.6 -l:libharfbuzz.so.0 \
    -o "$rt/libncfont.so"
PLATFORM_CC="$cc" IMAGE_TARGET=Linux NC_SYSTEM_RENDERERS=0 sh "$here/build_image.sh" "$rt"
cp "$rt"/*.txt "$rt"/*.md "$rt/licenses/"
ln -s libSDL3.so.0 "$rt/libSDL3.so"
cp -L "$loader" "$rt/ld-musl-x86_64.so.1"
loader=$rt/ld-musl-x86_64.so.1
chmod 755 "$loader"

# Verify the complete shared-library closure with musl, even on a glibc build host.
for lib in "$rt"/*.so*; do
    if readelf -dV "$lib" | grep -Eq 'GLIBC_|libc\.so\.6'; then
        echo "unexpected glibc dependency in $lib" >&2
        exit 1
    fi
    [ "$lib" = "$loader" ] || "$loader" --library-path "$rt" --list "$lib" >/dev/null
done
for test in font_check image_roundtrip; do
    "$cc" -std=c99 -I"$here" "$here/$test.c" -L"$rt" -Wl,--allow-shlib-undefined \
        -lncfont -lnc_image -o "$work/$test"
    "$loader" --library-path "$rt" "$work/$test"
done
if [ -n "${NC_FONT_TTF:-}" ]; then
    # Test the real fallback with no fonts visible to Fontconfig.
    printf '%s\n' '<fontconfig></fontconfig>' > "$work/empty.conf"
    FONTCONFIG_FILE="$work/empty.conf" FONTCONFIG_PATH="$work" \
        "$loader" --library-path "$rt" "$work/font_check"
fi
cp -a "$rt/." "$out/"
echo "Prepared SDL_RUNTIME=$out"
