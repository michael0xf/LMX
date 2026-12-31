#!/bin/sh
# Sourced by build.sh for native Win64 and Linux-to-Win64 builds.
# Build a real archive rather than passing 300 absolute paths to CreateProcess.
cfg="$here/win"
objects="$dir/win"
mkdir "$objects"
cd "$vendor"
# SDK headers take precedence over the compatibility stubs for TinyCC.
cfg_include=-I
if "$cc" -dM -E -x c - </dev/null 2>/dev/null | grep -q '^#define __MINGW64__ '; then
    cfg_include=-idirafter
fi
win_compile() {
    file=$1
    shift
    unit=${file##*/}
    "$cc" -std=c99 -DNDEBUG -D_WIN32_WINNT=0x0601 -DWIN32_LEAN_AND_MEAN -DNOGDI \
        "$cfg_include$cfg" -Imbedtls/include -Imbedtls/library '-DMBEDTLS_USER_CONFIG_FILE="win_mbedtls.h"' \
        -Izlib "$@" -c "$file" -o "$objects/$family-${unit%.c}.o"
}
. "$here/sources.sh"
family=tls
https_tls win_compile
family=z
https_inflate win_compile
family=curl
https_curl win_compile -include "$cfg/platform.h"
# MinGW-w64 supplies the Win32 declarations, intrinsics and import archives.
# Older TinyCC developer builds use the local shims and built-in archiver.
if "$cc" -dM -E -x c - </dev/null 2>/dev/null | grep -q '^#define __MINGW64__ '; then
    archiver=${WINDOWS_AR:-$("$cc" -print-prog-name=ar)}
    (cd "$objects" && "$archiver" rcs "$dir/https.a" ./*.o)
    printf '%s\n' "$dir/https.a" -lbcrypt -lkernel32 -lws2_32 -liphlpapi > "$dir/libs"
else
    family=msvcrt
    win_compile "$cfg/compat.c"
    (cd "$objects" && "$cc" -ar rcs "$dir/https.a" ./*.o)
    printf '%s\n' "$dir/https.a" "$cfg/bcrypt.def" "$cfg/kernel32.def" -lws2_32 > "$dir/libs"
fi
