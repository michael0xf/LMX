#!/bin/sh
# Run in python24/ in the extracted NT x86 SDK.
set -eu
py=${1:?pass the root of CPython 2.4 x86 with include and libs}
cc=${CC:-i686-w64-mingw32-gcc}
build() {
    "$cc" -Os -march=i686 -static-libgcc -I.. -I"$py/include" "$@" lmx24.c \
        "$py/libs/python24.lib" ../liblmx.dll.a -Wl,--stack,8388608
}
build -shared -o lmx24.pyd
build -DLMX_EMBED_PY24 -o embed.exe
