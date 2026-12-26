#!/bin/sh
# Usage: sh term/check.sh /path/to/built/tree. Reuse the owner's exact
# cJSON and libsodium objects, including the platform-specific build flags.
set -eu
[ "$#" = 1 ] || exit 2
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../../.." && pwd -P)
vendor=$root/third_party/lmx_c99_compact/vendor
tree=$(cd "$1" && pwd -P)
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
set -- -D_GNU_SOURCE -std=c99 "-I$vendor/cjson" \
    "-I$vendor/libsodium/src/libsodium/include" "$here/test.c"
case $(uname -s) in
    MINGW*|MSYS*|CYGWIN*)
        "${CC:-tcc}" "$@" "$tree/objects/"*.o -lws2_32 \
            "$root/lmx-dev/libraries/crypto/advapi32.lib.def" -o "$out/check.exe"
        cd "$out"
        ./check.exe test ;;
    *)
        "${CC:-tcc}" "$@" -D_DARWIN_C_SOURCE "$tree/obj/"*.o -pthread -lm -o "$out/check"
        cd "$out"
        ./check test ;;
esac
