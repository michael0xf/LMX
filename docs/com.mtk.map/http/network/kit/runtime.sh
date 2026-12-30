#!/bin/sh
# Exact runtime allow-list. Never copy test executables or a user's settings.
set -eu
. "$(dirname "$0")/../../../lmx_commander/native/build_options.sh"
require_graphics
[ "$#" = 2 ] || exit 2
case "$TARGET" in
    win) cp "$1/SDL3.dll" "$1/ncfont.dll" "$1/nc_image.dll" "$2/" ;;
    linux)
        cp -L "$1/libSDL3.so.0" "$1/libncfont.so" "$1/libnc_image.so" "$2/"
        if [ "${LMX_KIT_TARGET:-}" = linux ]; then
            # SDL and miniaudio open additional libraries at runtime. Include the same
            # allow-list in the build directory and in the distributed kit.
            for lib in ld-musl-x86_64.so.1 \
                libX11-xcb.so.1 libX11.so.6 libXau.so.6 libXcursor.so.1 libXdmcp.so.6 \
                libXext.so.6 libXfixes.so.3 libXi.so.6 libXrandr.so.2 libXrender.so.1 \
                libXss.so.1 libXtst.so.6 libasound.so.2 libbrotlicommon.so.1 \
                libbrotlidec.so.1 libbsd.so.0 libbz2.so.1 libdbus-1.so.3 libdecor-0.so.0 \
                libexpat.so.1 libffi.so.8 libfontconfig.so.1 libfreetype.so.6 \
                libglib-2.0.so.0 libgraphite2.so.3 libharfbuzz.so.0 libintl.so.8 \
                libpulse.so.0 libpulsecommon-17.0.so libasyncns.so.0 libsndfile.so.1 \
                libFLAC.so.12 libmp3lame.so.0 libmpg123.so.0 libogg.so.0 libopus.so.0 \
                libvorbis.so.0 libvorbisenc.so.2 \
                libmd.so.0 libpcre2-8.so.0 libpng16.so.16 libwayland-client.so.0 \
                libwayland-cursor.so.0 libwayland-egl.so.1 libxcb.so.1 libxkbcommon.so.0 libz.so.1
            do
                cp -L "$1/$lib" "$2/"
            done
            chmod 755 "$2/ld-musl-x86_64.so.1"
        else
            ln -s libSDL3.so.0 "$2/libSDL3.so"
        fi ;;
    mac)
        cp -L "$1/libSDL3.0.dylib" "$1/libncfont.dylib" "$1/libnc_image.dylib" "$2/"
        ln -s libSDL3.0.dylib "$2/libSDL3.dylib" ;;
    *) exit 2 ;;
esac
