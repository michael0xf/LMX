#!/bin/sh
# Link every member, including optional objects outside the test's call graph.
set -eu
[ "$#" = 5 ] || { echo 'usage: check.sh OUT WATT LIBZ_A LIBEXPAT_A LIBSODIUM_A' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
threads=$root/dev/k3-work/astra-web/x86/dos/threads
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP
"${DOS_CC:-i586-pc-msdosdjgpp-gcc}" -std=gnu99 -march=i386 -Os -Werror \
    -D_STRUCT_TIMESPEC -DLMX_DOS_FULL_THREADS=1 -I"$threads" -I"$2/inc" -I"$1/include/libxml2" -I"$1/include/apr-1" \
    "$here/check.c" "$threads/threads.c" -Wl,--whole-archive "$1/libxml2.a" "$1/libapr-1.a" "$1/libaprutil-1.a" \
    -Wl,--no-whole-archive "$3" "$4" "$5" "$2/lib/libwatt.a" -lm -lemu -o "$tmp/xmlapr.exe"
NE2000_COM= MEM=32 sh "$root/dev/k3-work/astra-web/x86/dos/threads/boot.sh" xmlapr \
    "$tmp/xmlapr.exe" >"$tmp/log" || { cat "$tmp/log"; exit 1; }
cat "$tmp/log"
for name in libxml2 libapr-1 libaprutil-1; do grep -q "^$name .* PASS" "$tmp/log"; done
