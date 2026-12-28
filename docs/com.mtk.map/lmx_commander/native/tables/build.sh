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
adapters=$vendor/../extensions/xlsxio/adapters
xml=$vendor/expat/lib
z=$vendor/zlib
mkdir -p "$dest"

# Adapt only the output transport in our build copy of XLSX I/O. The
# checked-in XML templates and cell emitters still come from the package.
# Normalize the checkout's line endings before comparing its POSIX checksum.
tr -d '\r' < "$vendor/xlsxio/lib/xlsxio_write.c" > "$dest/xlsxio_write.in"
if [ "$(cksum < "$dest/xlsxio_write.in" | awk '{print $1, $2}')" != "1702437223 46229" ]; then
    echo "XLSX I/O writer changed. Review xlsxio-owner.sed and port_xlsx_stream.inc." >&2
    exit 2
fi
sed -f "$here/xlsxio-owner.sed" "$dest/xlsxio_write.in" > "$dest/write.c"
if grep -Eq 'pthread_|CreateThread|WaitForSingleObject|pipe[(]|pipe_write|unlink[(]' "$dest/write.c"; then
    echo "Unexpected second XLSX output transport" >&2
    exit 2
fi

# Keep Expat's XML options. Its checked-in configure output also assumes a
# recent glibc. Select an entropy provider available on the target instead.
sed '/^#define HAVE_/d' "$vendor/expat/expat_config.h" > "$dest/expat_config.h"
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
for source in "$xml"/xmlparse.c "$xml"/xmlrole.c "$xml"/xmltok.c "$xml"/xcs.c "$xml/$entropy.c" \
        "$z"/deflate.c "$z"/trees.c "$z"/contrib/minizip/zip.c "$z"/contrib/minizip/unzip.c \
        "$z"/contrib/minizip/ioapi.c "$adapters"/sharedstrings_posix.c "$dest"/write.c "$here"/port_xlsx.c; do
    unit=${source##*/}
    "$cc" -std=c99 -Os -DNDEBUG -D_FILE_OFFSET_BITS=64 -D_LARGEFILE64_SOURCE=1 \
        -DXML_STATIC -DBUILD_XLSXIO_STATIC -DBUILD_XLSXIO -DUSE_MINIZIP -DNOCRYPT -DNOUNCRYPT \
        -I"$dest" -I"$here" -I"$xml" -I"$z" -I"$z/contrib" -I"$adapters" \
        -I"$vendor/xlsxio/include" -I"$vendor/xlsxio/lib" "$@" \
        -c "$source" -o "$dest/${unit%.c}.o"
done
