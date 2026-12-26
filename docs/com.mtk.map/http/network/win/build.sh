#!/bin/sh
# The Winsock client and the Linux owner exchange the same LMX messages.
set -eu
[ "$#" = 2 ] || { echo 'usage: sh win/build.sh TOOL NEW_DIRECTORY' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
network=$here/..
root=$(cd "$network/../../../.." && pwd)
TARGET=win sh "$network/client.sh" "$1" "$2"
out=$(cd "$2" && pwd)
lib=$root/lmx-dev/libraries
vendor=$root/third_party/lmx_c99_compact/vendor
case $(uname -s) in
    MINGW*|MSYS*|CYGWIN*) compiler=${CC:-tcc} ;;
    *) compiler=${CC:-x86_64-win32-tcc} ;;
esac
# Match the Windows target even when cross-compiling on a POSIX host.
. "$root/tools/lmx_dev/packages.sh"
packages_machine() { printf 'win'; }
LMX_LIBRARIES=$vendor
CFLAGS= LIBS= LMX_CSOURCES=
: > "$out/rows"
packages_write "$lib/crypto" crypto "$out/rows" || exit 2
packages_apply "$out/rows"
objects=
for source in $LMX_CSOURCES; do
    object=$out/objects/$(basename "$source" .c).o
    "$compiler" $CFLAGS -std=c99 -c "$source" -o "$object"
    objects="$objects $object"
done
CFLAGS="$CFLAGS -std=c99 -Werror -Wimplicit-function-declaration"
"$compiler" $CFLAGS -Wl,-stack=8388608 -I"$here" -I"$lib/wwm" -I"$vendor/cjson" \
    "$here/pins_advapi32.def" "$out/lmx.c" "$vendor/cjson/cJSON.c" \
    $objects $LIBS -lws2_32 -o "$out/lmx.exe"
"$compiler" $CFLAGS -municode "$here/keytool.c" "$here/pins_advapi32.def" \
    $objects $LIBS -o "$out/mix-keytool.exe"
if [ "${BUILD_NETWORK_TEST:-0}" = 1 ]; then
    "$compiler" $CFLAGS "$here/test_network_keys.c" "$here/pins_advapi32.def" \
        $objects $LIBS -o "$out/test_network_keys.exe"
fi
