#!/bin/sh
set -eu
[ "$#" = 1 ] || { echo 'usage: check.sh DATA_BUILD_DIR' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
threads=$here/../../threads
native=$(cd "$here/../../../../../../../docs/com.mtk.map/lmx_commander/native" && pwd)
out=$(cd "$1" && pwd)
test -s "$out/LMX.DB"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
python3 "$here/../headers.py" "$native" "$work/include"
cc=${DOS_CC:-i586-pc-msdosdjgpp-gcc}
set -- -std=gnu99 -march=i386 -Os -Wall -Wextra -Werror -I"$threads"
"$cc" "$@" -c "$threads/threads.c" -o "$work/threads.o"
"$cc" "$@" -Wno-unused-function -include "$here/../fs.h" $(cat "$out/cflags") \
    -I"$work/include" -I"$native" "$here/check.c" "$work/threads.o" \
    $(cat "$out/libs") -lemu -s -o "$work/dbtest.exe"
NOISE_SYS= MEM=${MEM:-32} TIMEOUT=${TIMEOUT:-180} sh "$threads/boot.sh" dbtest "$work/dbtest.exe" "$out/LMX.DB"
if [ -n "${NOISE_SYS:-}" ]; then
    : "${QEMU_I386:?the optional Argon2id test requires QEMU_I386}"
    MEM=${ROLE_MEM:-256} TIMEOUT=${TIMEOUT:-300} sh "$threads/boot.sh" 'dbtest roles' "$work/dbtest.exe"
fi
