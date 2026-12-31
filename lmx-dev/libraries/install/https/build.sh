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
. "$here/sources.sh"
https_tls compile
https_inflate compile
# The chat panel drives a multi handle from the UI thread. Keep DNS
# off that thread without changing the standalone installer or SDK.
set --
if [ "${LMX_CHAT:-0}" = 1 ]; then
    set -- -DHAVE_THREADS_POSIX=1 -DUSE_RESOLV_THREADED=1
fi
https_curl compile "$@"
ar rcs "$dir/https.a" "$dir"/*.o
printf '%s\n' "$dir/https.a" > "$dir/libs"
if [ "$target" = mac ]; then
    # libcurl's IPv6 initialization calls SCDynamicStoreCopyProxies and CFRelease.
    printf '%s\n' '-framework CoreFoundation' '-framework SystemConfiguration' >> "$dir/libs"
fi
