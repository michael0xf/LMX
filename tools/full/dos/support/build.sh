#!/bin/sh
# Runtime only. Never count this archive as a member of archives.txt.
set -eu
[ "$#" = 1 ] || { echo 'usage: build.sh OUT' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
cc=${DOS_CC:-i586-pc-msdosdjgpp-gcc}
ar=${DOS_AR:-i586-pc-msdosdjgpp-ar}
mkdir -p "$1"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for unit in math_dos time_dos posix_dos; do
    "$cc" -std=gnu99 -Os -march=i386 -fno-builtin -Wall -Wextra -Werror \
        -c "$here/$unit.c" -o "$tmp/$unit.o"
done
"$ar" rcs "$tmp/libsupport.a" "$tmp/math_dos.o" "$tmp/time_dos.o" "$tmp/posix_dos.o"
cp "$tmp/libsupport.a" "$1/libsupport.a"
