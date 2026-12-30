#!/bin/sh
# Link every object, then run actual local application paths, not just API probes.
set -eu
[ "$#" = 2 ] || { echo 'usage: check.sh LIBS_DIR DATA_ARCHIVE' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../../../.." && pwd)
src=$root/docs/com.mtk.map/lmx_commander/native
threads=$here/../../threads
cc=${DOS_CC:-i586-pc-msdosdjgpp-gcc}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP
"$cc" -std=gnu99 -march=i386 -Os -Werror -I"$src" -I"$threads" $(cat "$1/cflags") \
    "$here/check.c" "$threads/threads.c" -Wl,--whole-archive "$1/local.a" \
    -Wl,--no-whole-archive "$2" -lm -lemu -o "$tmp/check.exe"
MEM=${MEM:-32} sh "$threads/boot.sh" check "$tmp/check.exe" >"$tmp/log" || { cat "$tmp/log"; exit 1; }
cat "$tmp/log"
grep -q '^LMX DOS libraries PASS' "$tmp/log"
