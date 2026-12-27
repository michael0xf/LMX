#!/bin/sh
# The font runtime has a C ABI shared with DirectWrite and Core Text.
set -eu
. "$(dirname "$0")/../build_options.sh"
require_graphics
[ "$#" = 1 ] || { echo 'usage: sh gui/build_font_linux.sh OUT' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
if [ "${NC_FONT_TTF+x}" ]; then exec sh "$here/font_stb.sh" linux "$1"; fi
mkdir -p "$1"
flags=$(pkg-config --cflags fontconfig freetype2 harfbuzz)
libs=$(pkg-config --libs fontconfig freetype2 harfbuzz)
"${FONT_CC:-cc}" -std=c99 -Os -fPIC -shared -Wl,-z,defs -Wl,-soname,libncfont.so \
    $flags "$here/font_linux.c" $libs -o "$1/libncfont.so"
