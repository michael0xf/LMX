#!/bin/sh
# Called by the three native font builders only for an explicitly supplied TTF.
set -eu
. "$(dirname "$0")/../build_options.sh"
require_graphics
: "${NC_FONT_TTF:?set NC_FONT_TTF to a trusted monospaced TrueType font}"
[ -f "$NC_FONT_TTF" ] || { echo "No font file: $NC_FONT_TTF" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
stb=$here/../../../../../third_party/lmx_c99_compact/vendor/stb
mkdir -p "$2"
out=$(cd "$2" && pwd -P)
dir=$(mktemp -d "$out/.font.XXXXXXXX")
trap 'rm -rf "$dir"' EXIT
trap 'exit 1' INT TERM HUP
math=-lm
case $1 in
    linux) name=libncfont.so; cc=cc; set -- -shared -fPIC -Wl,-z,defs -Wl,-soname,libncfont.so ;;
    mac) name=libncfont.dylib; cc=clang; set -- -dynamiclib -fPIC -Wl,-install_name,@loader_path/libncfont.dylib ;;
    win)
        case $(uname -s) in
            MINGW*|MSYS*|CYGWIN*) cc=gcc ;;
            *) cc=x86_64-w64-mingw32-gcc ;;
        esac
        name=ncfont.dll
        set -- -m64 -shared
        case ${FONT_CC:-$cc} in
            *tcc|*tcc.exe) math= ;;
            *) set -- "$@" -static-libgcc ;;
        esac ;;
    *) exit 2 ;;
esac
sh "$here/embed_font.sh" "$NC_FONT_TTF" "$dir/nc_font_ttf.inc"
"${FONT_CC:-$cc}" -std=c99 -Os -Wall -Wextra -DNDEBUG "$@" ${FONT_CFLAGS:-} \
    -I"$dir" -isystem "$stb" "$here/font_stb.c" $math -o "$dir/$name"
cp "$stb/LICENSE" "$out/stb-LICENSE.txt"
mv "$dir/$name" "$out/$name"
