#!/bin/sh
# Build the Commander-specific network driver adapters. Keep all native
# client_*.o objects and the offline codecs in the catalog.
set -eu
[ "$#" = 1 ] || { echo "usage: ZIG=zig sh db/build.sh WASI_STAGE" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../../.." && pwd)
mkdir -p "$1/db"
dest=$(cd "$1/db" && pwd)
vendor=$root/third_party/lmx_c99_compact/vendor
mongo=$vendor/mongo_c_driver/src
tmp=$(mktemp -d "$dest/.headers.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP
. "$here/headers.sh"
version=$(sed -n "s/^PACKAGE_VERSION='\([0-9]*\)\.\([0-9]*\)'$/\1*10000+\2/p" "$vendor/postgresql/configure")
[ -n "$version" ]
for unit in sql mongo; do
    "${ZIG:-zig}" cc -target wasm32-wasi -mexception-handling -mllvm -wasm-enable-sjlj \
        -mllvm -wasm-use-legacy-eh=true -std=gnu11 "${OPT:--O1}" -g0 -fno-lto \
        -fno-sanitize=undefined -D_GNU_SOURCE -D_WASI_EMULATED_SIGNAL -D_WASI_EMULATED_GETPID \
        -D_WASI_EMULATED_PROCESS_CLOCKS -D_WASI_EMULATED_MMAN -DLMX_PQ_VERSION="$version" \
        -DBSON_STATIC -DMONGOC_STATIC -I"$root/lmx-dev/libraries/db/clients" \
        -I"$tmp" -I"$tmp/include" -I"$mongo/common/src" -I"$mongo/libbson/src" \
        -I"$mongo/libbson/src/bson" -I"$mongo/libmongoc/src" -I"$vendor/trilogy/inc" \
        -I"$vendor/postgresql/src/interfaces/libpq" -I"$vendor/postgresql/src/include" \
        -c "$here/$unit.c" -o "$dest/$unit.o"
done
