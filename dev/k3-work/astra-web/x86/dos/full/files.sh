#!/bin/sh
set -eu
here=$(cd "$(dirname "$0")" && pwd)
native=$(cd "$here/../../../../../../docs/com.mtk.map/lmx_commander/native" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP
python3 "$here/headers.py" "$native" "$tmp"
"${DOS_CC:-i586-pc-msdosdjgpp-gcc}" -march=i386 -std=gnu99 -Werror -Os -I"$here/../threads" -I"$tmp" -I"$native" "$here/files.c" -o "$tmp/FILES.EXE"
MEM=16 sh "$here/../threads/boot.sh" files "$tmp/FILES.EXE"
