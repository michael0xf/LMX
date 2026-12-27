#!/bin/sh
# Windows x64, native or cross, with the MinGW-w64 SDK.
set -eu
. "$(dirname "$0")/../build_options.sh"
require_graphics
[ "$#" = 1 ] || { echo 'usage: sh font_win.sh OUTPUT_DIRECTORY' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
if [ "${NC_FONT_TTF+x}" ]; then exec sh "$here/font_stb.sh" win "$1"; fi
mkdir -p "$1"
case $(uname -s) in
    MINGW*|MSYS*|CYGWIN*) cxx=g++ ;;
    *) cxx=x86_64-w64-mingw32-g++ ;;
esac
"${CXX:-$cxx}" -std=c++14 -Os -Wall -Wextra -m64 -shared -static-libstdc++ -static-libgcc \
    -o "$1/ncfont.dll" "$here/font_win.cpp" -ldwrite
