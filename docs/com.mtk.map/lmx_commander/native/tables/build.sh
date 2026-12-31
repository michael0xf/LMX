#!/bin/sh
# XLSX I/O, Expat and classic MiniZip, linked into both Commander front ends.
# The installer's https.a already supplies inflate, checksums and zutil.
set -eu
vendor=$1
dest=$2
target=$3
shift 3  # Optional instrumentation flags are also applied to the libraries.
cc=${CC:-tcc}
here=$(cd "$(dirname "$0")" && pwd -P)
case $target in
    linux)
        entropy=random_dev_urandom
        set -- "$@" -D_GNU_SOURCE -DXML_DEV_URANDOM ;;
    mac)
        entropy=random_arc4random_buf
        set -- "$@" -D_DARWIN_C_SOURCE -DHAVE_ARC4RANDOM_BUF ;;
    win)
        entropy=random_rand_s
        set -- "$@" -U_WIN32_WINNT -D_WIN32_WINNT=0x0601 -DWIN32_LEAN_AND_MEAN
        # MinGW has fopen64, ftello64, fseeko64. TinyCC exposes the CRT names.
        if ! "$cc" -dM -E -x c - </dev/null 2>/dev/null | grep -q '^#define __MINGW64__ '; then
            set -- "$@" -I"$here/../win" -Dfopen64=fopen -Dftello64=_ftelli64 -Dfseeko64=_fseeki64
        fi ;;
    *) exit 2 ;;
esac
build() {
    path=$1
    unit=${path##*/}
    shift
    "$cc" -std=c99 -Os -DNDEBUG -D_FILE_OFFSET_BITS=64 -D_LARGEFILE64_SOURCE=1 \
        "$@" -c "$path" -o "$dest/${unit%.c}.o"
}
. "$here/sources.sh"
for source in "$z"/deflate.c "$z"/trees.c; do build "$source" -I"$z" "$@"; done
