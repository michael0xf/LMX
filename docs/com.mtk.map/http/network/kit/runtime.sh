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
        ln -s libSDL3.so.0 "$2/libSDL3.so" ;;
    mac)
        cp -L "$1/libSDL3.0.dylib" "$1/libncfont.dylib" "$1/libnc_image.dylib" "$2/"
        ln -s libSDL3.0.dylib "$2/libSDL3.dylib" ;;
    *) exit 2 ;;
esac
