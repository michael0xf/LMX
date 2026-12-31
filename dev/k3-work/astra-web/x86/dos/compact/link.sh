#!/bin/sh
set -eu
[ "$#" -ge 4 ] || { echo "usage: link.sh DEPS_DIR BUILD_DIR OUTPUT_EXE MAIN.o [UI.o ...]" >&2; exit 2; }
deps=$1
build=$2
exe=$3
shift 3
temp=$(mktemp -d "$(dirname "$exe")/.compact-link.XXXXXXXX")
trap 'rm -rf "$temp"' EXIT
trap 'exit 1' HUP INT TERM
"${DOS_CC:-i586-pc-msdosdjgpp-gcc}" -march=i386 -s -o "$temp/lmx.exe" "$@" "$build/loader.o" "$build/threads.o" \
    -Wl,--start-group $(cat "$deps/libs/libs" "$deps/net/libs" "$deps/data/libs") \
    -Wl,--end-group -lm -lemu
mv "$temp/lmx.exe" "$exe"
