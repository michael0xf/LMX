#!/bin/sh
# Common database and spreadsheet objects shared by both WASI display modes.
set -eu
[ "$#" = 1 ] || { echo "usage: ZIG=zig sh services.sh WASI_STAGE" >&2; exit 2; }
port=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$port/../../../../.." && pwd)
mkdir -p "$1/services"
dest=$(cd "$1/services" && pwd)
vendor=$root/third_party/lmx_c99_compact/vendor
db=$root/lmx-dev/libraries/db
mongo=$vendor/mongo_c_driver/src
here=$root/docs/com.mtk.map/lmx_commander/native/tables
tmp=$(mktemp -d "$dest/.headers.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP
build() {
    # Use liblmx_minizip.a from the WASI catalog. Its zipOpen API must
    # have one owner even when the spreadsheet writer is linked too.
    case "$1" in "$vendor"/zlib/contrib/minizip/*.c) return 0 ;; esac
    unit=${1##*/}
    case "$1" in "$db"/clients/*) unit=client_$unit ;; esac
    source=$1
    shift
    "${ZIG:-zig}" cc -target wasm32-wasi -mexception-handling -mllvm -wasm-enable-sjlj -mllvm -wasm-use-legacy-eh=true -std=gnu11 "${OPT:--O0}" -g0 -fno-lto \
        -fno-sanitize=undefined -Wno-everything -Werror=implicit-function-declaration \
        -D_GNU_SOURCE -DNDEBUG -D_WASI_EMULATED_SIGNAL -D_WASI_EMULATED_GETPID \
        -D_WASI_EMULATED_PROCESS_CLOCKS -D_WASI_EMULATED_MMAN \
        "$@" -c "$source" -o "$dest/${unit%.c}.o"
}
for name in navigator page rows transfer; do
    build "$db/$name.c" -DLMX_NAV_SERVERS -I"$db" -I"$db/clients" -I"$vendor/sqlite3"
done
# Keep the same XLSX writer and XML configuration as the native owner.
entropy=random_arc4random_buf
set -- -DHAVE_ARC4RANDOM_BUF -DUSE_FILE32API -Dfopen64=fopen -Dftello64=ftello -Dfseeko64=fseeko
. "$here/sources.sh"
for file in "$z"/deflate.c "$z"/trees.c; do build "$file" -I"$z"; done

# Reuse header generation from the WASI library builds. Configure public
# MongoDB client declarations for the TLS-enabled transport required by LMX.
. "$port/db/headers.sh"
for name in clients remote write write_mysql write_pg write_mongo; do
    build "$db/clients/$name.c" -DLMX_NAV_SERVERS -DBSON_STATIC -DMONGOC_STATIC -I"$vendor/sqlite3" \
        -I"$tmp" -I"$tmp/include" -I"$mongo/common/src" -I"$mongo/libbson/src" \
        -I"$mongo/libbson/src/bson" -I"$mongo/libmongoc/src" -I"$vendor/trilogy/inc" \
        -I"$vendor/postgresql/src/interfaces/libpq" -I"$vendor/postgresql/src/include"
done
