#!/bin/sh
# Commander consumes a plain C API. Only this dylib needs the Apple SDK.
set -eu
. "$(dirname "$0")/../build_options.sh"
require_graphics
[ "$#" = 1 ] || { echo 'usage: sh font_mac.sh OUTPUT_DIRECTORY' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
if [ "${NC_FONT_TTF+x}" ]; then exec sh "$here/font_stb.sh" mac "$1"; fi
mkdir -p "$1"
"${FONT_CC:-clang}" -std=c99 -Os -Wall -Wextra -dynamiclib "$here/font_mac.c" \
    -framework CoreFoundation -framework CoreText -framework CoreGraphics \
    -Wl,-install_name,@loader_path/libncfont.dylib -o "$1/libncfont.dylib"
