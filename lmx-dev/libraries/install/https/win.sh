#!/bin/sh
# Sourced by build.sh for native Win64 TinyCC and x86_64-win32-tcc.
# Build a real archive rather than passing 300 absolute paths to CreateProcess.
cfg="$here/win"
objects="$dir/win"
mkdir "$objects"
cd "$vendor"
win_compile() {
    file=$1
    shift
    unit=${file##*/}
    "$cc" -std=c99 -DNDEBUG -D_WIN32_WINNT=0x0601 -DWIN32_LEAN_AND_MEAN -DNOGDI \
        -I"$cfg" -Imbedtls/include -Imbedtls/library '-DMBEDTLS_USER_CONFIG_FILE="win_mbedtls.h"' \
        -Izlib "$@" -c "$file" -o "$objects/$family-${unit%.c}.o"
}
family=tls
for src in mbedtls/library/*.c; do win_compile "$src"; done
family=z
for name in adler32 crc32 inffast inflate inftrees zutil; do win_compile "zlib/$name.c"; done
family=curl
for src in $(awk '/^LIB_.*CFILES =/ { inlist=1; next } inlist && /\.c( |$)/ {print $1} !/\\$/ { inlist=0 }' curl/lib/Makefile.inc); do
    win_compile "curl/lib/$src" -Icurl/include -Icurl/lib -include "$cfg/platform.h" \
        -DCURL_STATICLIB -DBUILDING_LIBCURL -DHAVE_CONFIG_H
done
family=msvcrt
win_compile "$cfg/compat.c"
(cd "$objects" && "$cc" -ar rcs "$dir/https.a" ./*.o)
printf '%s\n' "$dir/https.a" "$cfg/bcrypt.def" "$cfg/kernel32.def" -lws2_32 > "$dir/libs"
