#!/bin/sh
# Use the same pinned Dyad sources and per-actor event loop as the native application.
set -eu
[ "$#" = 1 ] || { echo 'usage: ZIG=zig sh network/build.sh WASI_STAGE' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../../.." && pwd)
app=$root/docs/com.mtk.map/http/app
vendor=$root/third_party/lmx_c99_compact/vendor
mkdir -p "$1/network"
out=$(cd "$1/network" && pwd)
tmp=$(mktemp -d "$out/.dyad.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT HUP TERM
printf 'source\t%s/dyad/src/dyad.c\n' "$vendor" > "$tmp/rows"
sh "$app/prepare.sh" "$vendor" "$tmp/dyad" "$tmp/rows"
set -- "${ZIG:-zig}" cc -target wasm32-wasi -mexception-handling -mllvm -wasm-enable-sjlj \
    -mllvm -wasm-use-legacy-eh=true -fno-lto -std=gnu11 "${OPT:--O1}" -g0 \
    -fno-sanitize=undefined -D_GNU_SOURCE -D_WASI_EMULATED_SIGNAL \
    -D_WASI_EMULATED_GETPID -D_WASI_EMULATED_MMAN -D_WASI_EMULATED_PROCESS_CLOCKS \
    -I"$here/../include" -Werror=implicit-function-declaration
"$@" -I"$app" -I"$tmp/dyad" -I"$vendor/dyad/src" -c "$here/network.c" -o "$tmp/dyad.o"
"$@" -I"$vendor/curl/include" -DCURL_STATICLIB -c "$here/transfer.c" -o "$tmp/transfer.o"
mv "$tmp/dyad.o" "$tmp/transfer.o" "$out/"
