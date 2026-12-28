#!/bin/sh
# Terminal edition. Share the window's memory-only PDFio reader, TIFF
# configuration and codec with the existing zlib objects from Tables/HTTPS.
set -eu
vendor=$(cd "$1" && pwd)
mkdir -p "$2"
dir=$(cd "$2" && pwd)
here=$(cd "$(dirname "$0")/../gui" && pwd)
out=$dir
cc=${CC:-tcc}
libs=
case $3 in
    win) name=terminal.dll ;;
    linux) name=terminal.so ;;
    mac) name=terminal.dylib ;;
    *) exit 2 ;;
esac
set -- "$here/image.c" "$vendor/miniz/miniz_tdef.c"
. "$here/image_tiff.sh"
. "$here/image_pdfio.sh"
# Compile each source separately to support TinyCC. Only pass the common
# include paths, leaving SDL, WebP, SVG and shared-library flags out.
for unit do
    case $unit in
        "$vendor"/zlib/*.c) continue ;;
        *.c) ;;
        *) continue ;;
    esac
    "$cc" -std=c99 -Os -DNDEBUG -DNC_IMAGE_TERMINAL \
        -I"$vendor/stb" -I"$vendor/qoi" -I"$vendor/miniz" \
        -I"$dir/tiff" -I"$vendor/libtiff/libtiff" -I"$vendor/zlib" \
        -I"$dir/pdfio" -I"$here" \
        -DMINIZ_NO_ARCHIVE_APIS -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES \
        -c "$unit" -o "$dir/${unit##*/}.o"
done
