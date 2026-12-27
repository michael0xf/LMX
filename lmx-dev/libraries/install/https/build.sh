#!/bin/sh
# Build the bundled transport. No downloads, pkg-config or host libcurl.
set -eu
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../.." && pwd -P)
vendor=$root/third_party/lmx_c99_compact/vendor
mkdir -p "$1"
dir=$(cd "$1" && pwd -P)
if [ -f "$here/ca.sh" ]; then sh "$here/ca.sh" "$dir"; fi
case $(uname -s) in
    Darwin) host=mac; compiler=clang ;;
    Linux) host=linux; compiler=tcc ;;
    MINGW*|MSYS*|CYGWIN*) host=win; compiler=tcc ;;
    *) exit 2 ;;
esac
target=${TARGET:-$host}
if [ "$target" = win ] && [ "$host" != win ]; then compiler=x86_64-win32-tcc; fi
cc=${CC:-$compiler}
if [ "$target" = win ]; then
    . "$here/win.sh"
    exit 0
fi
[ "$target" = "$host" ] || exit 2
cd "$vendor"
compile() {
    object=$(printf '%s' "$1" | tr / _)
    src=$1; shift
    "$cc" -std=c99 -Os -DNDEBUG -D_GNU_SOURCE -D_DARWIN_C_SOURCE -I"$here" -Imbedtls/include -Imbedtls/library \
        '-DMBEDTLS_USER_CONFIG_FILE="tls.h"' -Izlib "$@" -c "$src" -o "$dir/$object.o"
}
for src in mbedtls/library/*.c; do compile "$src"; done
for name in adler32 crc32 inffast inflate inftrees zutil; do compile "zlib/$name.c"; done
# The chat panel drives a multi handle from the UI thread. Keep DNS
# off that thread without changing the standalone installer or SDK.
set --
if [ "${LMX_CHAT:-0}" = 1 ]; then
    set -- -DHAVE_THREADS_POSIX=1 -DUSE_RESOLV_THREADED=1
fi
for src in $(awk '/^LIB_.*CFILES =/ { inlist=1; next } inlist && /\.c( |$)/ {print $1} !/\\$/ { inlist=0 }' curl/lib/Makefile.inc); do
    compile "curl/lib/$src" -Icurl/include -Icurl/lib -DCURL_STATICLIB -DBUILDING_LIBCURL -DHAVE_CONFIG_H "$@"
done
ar rcs "$dir/https.a" "$dir"/*.o
printf '%s\n' "$dir/https.a" > "$dir/libs"
if [ "$target" = mac ]; then
    # libcurl's IPv6 initialization calls SCDynamicStoreCopyProxies and CFRelease.
    printf '%s\n' '-framework CoreFoundation' '-framework SystemConfiguration' >> "$dir/libs"
fi
