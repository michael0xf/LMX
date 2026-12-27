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
# Same byte array format as native/build.sh. A signature check catches a
# wrong file type, but only the builder can vouch for the font itself.
od -An -v -tu1 < "$NC_FONT_TTF" > "$dir/bytes"
awk 'NR == 1 {if ($1 != 0 || $2 != 1 || $3 != 0 || $4 != 0) exit 1; tables=$5*256+$6}
     {for (i=1;i<=NF;i++) printf "%d,",$i; print ""; n+=NF}
     END {if (!tables || n<12+16*tables) exit 1}' "$dir/bytes" > "$dir/nc_font_ttf.inc" ||
    { echo "Expected a single TrueType font: $NC_FONT_TTF" >&2; exit 2; }
"${FONT_CC:-$cc}" -std=c99 -Os -Wall -Wextra -DNDEBUG "$@" ${FONT_CFLAGS:-} \
    -I"$dir" -isystem "$stb" "$here/font_stb.c" $math -o "$dir/$name"
cp "$stb/LICENSE" "$out/stb-LICENSE.txt"
mv "$dir/$name" "$out/$name"
