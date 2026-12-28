#!/bin/sh
# Linux host, MinGW-w64 POSIX compiler. Target archives only on stdout.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
src=$(cd "$here/../../../../../third_party/lmx_c99_compact/vendor" && pwd)
out=$1
export CC=${LMX_DB_CC:-x86_64-w64-mingw32-gcc}
[ "$("$CC" -dumpmachine)" = x86_64-w64-mingw32 ] || { echo 'Expected MinGW-w64 x64' >&2; exit 2; }
jobs=${LMX_DB_JOBS:-2}
# Explicit paths prevent discovery of host SDKs during cross-compilation.
configure() {
    cmake -S "$1" -B "$2" -G Ninja -DCMAKE_BUILD_TYPE=MinSizeRel \
        -DCMAKE_SYSTEM_NAME=Windows -DCMAKE_SYSTEM_PROCESSOR=x86_64 \
        -DCMAKE_C_COMPILER="$CC" -DCMAKE_RC_COMPILER=x86_64-w64-mingw32-windres \
        -DCMAKE_FIND_ROOT_PATH_MODE_LIBRARY=ONLY -DCMAKE_FIND_ROOT_PATH_MODE_INCLUDE=ONLY \
        -DCMAKE_FIND_ROOT_PATH_MODE_PACKAGE=ONLY -DBUILD_TESTING=OFF \
        -DCMAKE_INSTALL_PREFIX="$out/ssl" -DCMAKE_INSTALL_LIBDIR=lib \
        -DSSL_PREFIX="$out/ssl" -DPG_PREFIX="$out/pg" -DMYSQL_PREFIX="$out/my"
}
{
    configure "$src/openssl" "$out/openssl"
    cmake --build "$out/openssl" --target install --parallel "$jobs"
    sh "$here/trilogy.sh" "$out/my" "$out/ssl"
    sh "$here/postgresql.sh" "$out/pg" "$out/ssl"
    configure "$here" "$out/mongo"
    cmake --build "$out/mongo" --target lmx_server_clients --parallel "$jobs"
    "$CC" -static -Os -std=c99 -I"$out/my/include" -I"$out/ssl/include" \
        "$here/test_socket.c" "$out/my/libtrilogy.a" -L"$out/ssl/lib" \
        -lssl -lcrypto -lws2_32 -lcrypt32 -ladvapi32 -lbcrypt -o "$out/test_socket.exe"
} >&2
cat "$out/mongo/libs"
