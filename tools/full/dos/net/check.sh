#!/bin/sh
# NET has the nine archives and include/openssl. The DJGPP build of
# libsodium provides lmx_dos_random, used by the mbedTLS entropy adapter.
set -eu
[ "$#" -eq 4 ] || { echo 'usage: check.sh NET WATT LIBZ_A LIBSODIUM_A' >&2; exit 2; }
: "${NOISE_SYS:?set NOISE_SYS to the real NOISE386.SYS for FreeDOS TLS}"
net=$1
watt=$2
zlib=$3
sodium=$4
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
vendor=$root/third_party/lmx_c99_compact/vendor
threads=$root/dev/k3-work/astra-web/x86/dos/threads
cc=${DOS_CC:-i586-pc-msdosdjgpp-gcc}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP
"$cc" -std=gnu99 -march=i386 -Os -Werror -I"$net/include" -Dmain=openssl_offline \
    -c "$vendor/openssl/example.c" -o "$tmp/openssl.o"
"$cc" -std=gnu99 -march=i386 -Os -Werror -I"$threads" -I"$net/include" \
    -DLMX_DOS_FULL_THREADS=1 -D_STRUCT_TIMESPEC -I"$watt/inc" -I"$vendor/hiredis" -DWATT32 -I"$vendor/cares/include" \
    -I"$threads/../full/net" -I"$vendor/mbedtls/include" '-DMBEDTLS_USER_CONFIG_FILE="tls.h"' \
    -DLIBSSH2_STATIC -I"$vendor/libssh2/include" -DCURL_STATICLIB -I"$vendor/curl/include" \
    "$here/check.c" "$tmp/openssl.o" "$threads/threads.c" -Wl,--start-group \
    "$net/libcrypto.a" "$net/libssl.a" "$net/libcurl.a" "$net/libssh2.a" \
    "$net/libmbedtls.a" "$net/libmbedx509.a" "$net/libmbedcrypto.a" "$net/libcares.a" \
    "$net/liblmx_db_hiredis.a" "$zlib" "$sodium" "$watt/lib/libwatt.a" -Wl,--end-group -lemu -o "$tmp/check.exe"
NE2000_COM= MEM=32 sh "$threads/boot.sh" check "$tmp/check.exe" >"$tmp/log" || { cat "$tmp/log"; exit 1; }
cat "$tmp/log"
grep -q '^FreeDOS Full network libraries PASS' "$tmp/log"
