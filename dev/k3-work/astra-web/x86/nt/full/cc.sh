#!/bin/sh
set -eu
cc=${NT_CC:-i686-w64-mingw32-gcc-win32}
# The native dependency scripts use this macro probe to select MinGW vs TinyCC.
# Use the MinGW SDK path for both widths. Do not define it in actual compiles.
if [ "${1:-}" = -dM ]; then
    "$cc" "$@" | sed 's/^#define __MINGW32__ /#define __MINGW64__ /'
    exit
fi
exec "$cc" -m32 -march=i686 -ffunction-sections -fdata-sections "$@"
