#!/bin/sh
# Compile the real Sokol front end and utility layers against SDL3 software.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
pkg="$root/third_party/lmx_c99_compact"
dos="$root/dev/k3-work/astra-web/x86/dos"
cc=${DOS_CC:-${CC:-i586-pc-msdosdjgpp-gcc}}
ar=${DOS_AR:-${AR:-$("$cc" -print-prog-name=ar)}}
mkdir -p "${1:?output directory}"
cd "$1"
python3 -B "$here/sokol.py" "$pkg"
set -- -march=i386 -std=gnu99 -Os -DLMX_DOS_FULL_THREADS=1 -DSOKOL_DOS -DNDEBUG \
       -I"$dos/threads" -include pthread.h -I"$here" -Isokol -I"$pkg/vendor/sokol" \
       -I"$pkg/vendor/sokol/util" -I"$pkg/vendor/sdl3/include"
"$cc" "$@" -c sokol/sokol_renderer.c -o renderer.o
"$cc" "$@" -c "$pkg/extensions/graphics/src/sokol_util.c" -o util.o
rm -f liblmx_graphics_sokol.a
"$ar" rcs liblmx_graphics_sokol.a renderer.o util.o
