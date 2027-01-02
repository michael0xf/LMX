#!/bin/sh
# Link the common client and navigator exactly as used by the WASI Commander.
set -eu
[ "$#" = 2 ] || { echo "usage: ZIG=zig sh db/check.sh WASI_STAGE ABI_FULL" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../../.." && pwd)
stage=$(cd "$1" && pwd)
abi=$(cd "$2" && pwd)
d=$root/dev/k3-work/cloud-opus-2/wasm
[ -f "$stage/services/client_clients.o" ] || sh "$here/../services.sh" "$stage"
sh "$here/build.sh" "$stage"
tmp=$(mktemp -d "$stage/.db-check.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP
vendor=$root/third_party/lmx_c99_compact/vendor
mongo=$vendor/mongo_c_driver/src
. "$here/headers.sh"
"${ZIG:-zig}" cc -target wasm32-wasi -mexception-handling -mllvm -wasm-enable-sjlj \
    -mllvm -wasm-use-legacy-eh=true -O1 -fno-lto -fno-sanitize=undefined \
    -Dpthread_create=lmx_pthread_create -Dpthread_getattr_np=lmx_pthread_getattr_np \
    -Dpthread_cond_timedwait=lmx_pthread_cond_timedwait -Wno-unused-command-line-argument \
    -D_WASI_EMULATED_SIGNAL -D_WASI_EMULATED_GETPID -D_WASI_EMULATED_PROCESS_CLOCKS -D_WASI_EMULATED_MMAN \
    -DBSON_STATIC -DMONGOC_STATIC -I"$tmp" -I"$tmp/include" -I"$mongo/common/src" \
    -I"$mongo/libbson/src" -I"$mongo/libbson/src/bson" -I"$mongo/libmongoc/src" -I"$vendor/trilogy/inc" \
    -I"$vendor/postgresql/src/interfaces/libpq" -I"$vendor/postgresql/src/include" \
    -I"$root/lmx-dev/libraries/db/clients" -I"$root/third_party/lmx_c99_compact/vendor/sqlite3" \
    -o "$tmp/check.wasm" "$here/check.c" "$stage"/services/client_*.o "$stage"/db/*.o \
    "$root/tools/embedded/wasi/system.c" "$d/system.c" "$d/tag.s" "$abi"/*.a \
    -lwasi-emulated-signal -lwasi-emulated-mman -lwasi-emulated-getpid \
    -lwasi-emulated-process-clocks -Wl,--stack,8388608 -Wl,-s
node --no-addons "$here/loopback.mjs" "$tmp/check.wasm" "$abi"
"${ZIG:-zig}" cc -target wasm32-wasi -mexception-handling -mllvm -wasm-enable-sjlj \
    -mllvm -wasm-use-legacy-eh=true -O1 -fno-lto -fno-sanitize=undefined \
    -I"$root/lmx-dev/libraries/db" -I"$vendor/sqlite3" \
    -o "$tmp/move.wasm" "$here/rows-check.c" "$stage/services/rows.o" \
    "$abi/liblmx_sqlite3.a" -lwasi-emulated-signal -lwasi-emulated-mman \
    -lwasi-emulated-getpid -lwasi-emulated-process-clocks -Wl,--stack,8388608 -Wl,-s
node --no-addons "$here/rows-check.mjs" "$tmp/move.wasm"
