#!/bin/sh
# Reuse the HTTP and TLS fixtures from the embedded library's tests.
set -eu
[ "$#" = 1 ] || { echo 'usage: sh check-transfer.sh ABI_FULL' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../../.." && pwd)
abi=$(cd "$1" && pwd)
vendor=$root/third_party/lmx_c99_compact/vendor
tmp=$(mktemp -d "${TMPDIR:-/tmp}/lmx-transfer.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' HUP INT TERM
sh "$here/build.sh" "$tmp"
"${ZIG:-zig}" cc -target wasm32-wasi -Oz -fno-lto -mexception-handling -mexec-model=reactor \
    -I"$vendor/curl/include" -I"$vendor/klib" -DCURL_STATICLIB \
    "$root/tools/embedded/wasi/transfer/client.c" -Wl,--export=wt_read,--export=malloc,--export=free \
    "$tmp/network/dyad.o" "$tmp/network/transfer.o" "$abi/liblmx_klib.a" "$abi/libcurl.a" \
    "$abi/libz.a" "$abi/libssl.a" "$abi/libcrypto.a" -lwasi-emulated-getpid -lwasi-emulated-signal \
    -o "$tmp/client.wasm"
node "$here/check/transfer.mjs" "$tmp/client.wasm"
"${ZIG:-zig}" cc -target wasm32-wasi -Oz -fno-lto -mexception-handling \
    -I"$here" -I"$root/lmx-dev/libraries/install/https" -I"$vendor/curl/include" \
    -I"$vendor/libssh2/include" -DLMX_NAV_SERVERS -DLIBSSH2_STATIC -DMSG_NOSIGNAL=0x4000 \
    "$here/check/ssh.c" "$tmp/network/dyad.o" "$tmp/network/transfer.o" \
    "$abi/libssh2.a" "$abi/libmbedcrypto.a" "$abi/libp256m.a" "$abi/libeverest.a" "$abi/libcurl.a" "$abi/libz.a" "$abi/libssl.a" "$abi/libcrypto.a" \
    -lwasi-emulated-getpid -lwasi-emulated-signal -o "$tmp/ssh.wasm"
node "$here/check/ssh.mjs" "$tmp/ssh.wasm"
