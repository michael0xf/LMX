#!/bin/sh
set -eu
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
cc=${DOS_CC:-i586-pc-msdosdjgpp-gcc}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sh "$here/build.sh" "$tmp"
"$cc" -std=gnu99 -Os -march=i386 -fno-builtin -Wall -Wextra -Werror \
    "$here/check.c" "$tmp/libsupport.a" -lm -lemu -o "$tmp/check.exe"
sh "$root/dev/k3-work/astra-web/x86/dos/threads/boot.sh" check "$tmp/check.exe"
