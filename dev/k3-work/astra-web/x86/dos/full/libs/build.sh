#!/bin/sh
# Cross-compile the local Commander packages for both FreeDOS displays.
set -eu
[ "$#" = 1 ] || { echo 'usage: build.sh OUT_DIR' >&2; exit 2; }
self=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$self/../../../../../../.." && pwd)
vendor=${LMX_LIBRARIES:-$root/third_party/lmx_c99_compact/vendor}
native=$root/docs/com.mtk.map/lmx_commander/native
cc=${DOS_CC:-i586-pc-msdosdjgpp-gcc}
ar=${DOS_AR:-$("$cc" -print-prog-name=ar)}
if ! "$ar" --version >/dev/null 2>&1; then ar=ar; fi
mkdir -p "$1"
out=$(cd "$1" && pwd)
dir=$(mktemp -d "$out/.local.XXXXXXXX")
trap 'rm -rf "$dir"' EXIT
trap 'exit 1' INT TERM HUP
cat > "$dir/cflags" <<FLAGS
-I$vendor/libvterm/include -I$vendor/decnumber -DDECNUMDIGITS=34 -I$vendor/cjson -I$vendor/miniz -DMINIZ_NO_DEFLATE_APIS -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES -I$vendor/xlsxio/include -DBUILD_XLSXIO_STATIC -I$native/tables -I$native/panels -I$vendor/geodesic/src -I$vendor/expat/lib -DXML_STATIC -DXXH_NO_XXH3 -I$vendor/xxhash -I$vendor/md4c/src -I$vendor/jsmn -I$vendor/qrcodegen/c -I$vendor/quirc/lib -I$vendor/kissfft -Dkiss_fft_scalar=double -DMA_NO_RUNTIME_LINKING
FLAGS
echo "$out/local.a -lm" > "$dir/libs"
mkdir "$dir/obj"
build() {
    unit=${1##*/}
    case $1 in "$vendor/libwebp/"*) unit=webp_${unit} ;; esac
    src=$1
    shift
    "$cc" -march=i386 -std=gnu99 -Os -DNDEBUG -Wno-attributes -Werror=implicit-function-declaration "$@" -c "$src" -o "$dir/obj/${unit%.c}.o"
}
here=$native/gui
name=terminal
libs=
# libtiff uses uint32_t (unsigned long in DJGPP) for its destination.
# Both representations have the same size. Compile these codecs without
# type-based alias optimisations and keep the original pixel format.
sed 's/defined(__TINYC__) && defined(NC_IMAGE_TERMINAL)/defined(__DJGPP__)/' "$here/image.c" > "$dir/image.c"
sed 's/Oriented(t, w, h, dst,/Oriented(t, w, h, (uint32_t *)dst,/' "$here/image_tiff.h" > "$dir/image_tiff.h"
# Reuse the desktop codec manifest and its GIF writer fixes. No separate
# shared object or system renderer is required on FreeDOS.
webp=$vendor/libwebp
mkdir -p "$dir/src/webp"
echo '/* Portable WebP without SIMD or worker threads. */' > "$dir/src/webp/config.h"
sed -n '/^set -- "\$here\/image.c"/,/^set -- .*yxml\/yxml.c"/p' "$here/build_image.sh" > "$dir/codecs.sh"
. "$dir/codecs.sh"
test -s "$dir/msf_gif.h"
cp "$vendor/msf_gif/LICENSE_NOTICE.txt" "$out/msf_gif-LICENSE.txt"
cp "$vendor/yxml/COPYING" "$out/yxml-COPYING.txt"
cp "$webp/COPYING" "$out/libwebp-COPYING.txt"
cp "$webp/PATENTS" "$out/libwebp-PATENTS.txt"
# DJGPP already supplies O_BINARY, tm_gmtoff and 32-bit off_t.
sed -i '/^# *define O_BINARY/d' "$dir/pdfio/pdfio-private.h" "$dir/pdfio/ttf.c"
sed -i '/^#ifndef _WIN32 .*off_t/s/^#ifndef _WIN32/#if !defined(__DJGPP__) \&\& !defined(_WIN32)/' "$dir/pdfio/pdfio-file.c"
# Watt-32 bundles a private, older zlib. Three internal symbols there
# still have upstream names. Keep both sets of compression tables local.
for src do
    case $src in
        "$here/image.c") src=$dir/image.c ;;
        "$vendor/miniz/miniz.c"|"$vendor/miniz/miniz_tinfl.c") continue ;;
        *.c) ;;
        *) continue ;;
    esac
    build "$src" -Dinflate_fast=nc_inflate_fast -Dinflate_table=nc_inflate_table \
        -Dinflate_copyright=nc_inflate_copyright -DHAVE_CONFIG_H -DWEBP_EXTERN=extern -I"$dir" -I"$webp" -I"$vendor/yxml" \
        -DHAVE_TM_GMTOFF -fno-strict-aliasing -I"$vendor/stb" -I"$vendor/qoi" -I"$vendor/miniz" \
        -I"$dir/tiff" -I"$vendor/libtiff/libtiff" -I"$vendor/zlib" -I"$dir/pdfio" -I"$here" \
        -DMINIZ_NO_ARCHIVE_APIS -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES
done
for src in "$vendor/zlib/compress.c" "$vendor/zlib/uncompr.c"; do build "$src" -I"$vendor/zlib"; done
# Use the checked XLSX writer and its single-owner stream, MiniZip's FILE32
# API, and the DOS salt reader. DJGPP has 32-bit file offsets.
xml=$vendor/expat/lib
z=$vendor/zlib
adapters=$vendor/../extensions/xlsxio/adapters
here=$native/tables
tr -d '\r' < "$vendor/xlsxio/lib/xlsxio_write.c" > "$dir/xlsxio_write.in"
[ "$(cksum < "$dir/xlsxio_write.in" | awk '{print $1, $2}')" = '1702437223 46229' ] ||
    { echo 'Review the XLSX I/O writer before updating the DOS build.' >&2; exit 1; }
sed -f "$here/xlsxio-owner.sed" "$dir/xlsxio_write.in" > "$dir/write.c"
sed '/^#define HAVE_/d' "$vendor/expat/expat_config.h" > "$dir/expat_config.h"
for src in "$xml/xmlparse.c" "$xml/xmlrole.c" "$xml/xmltok.c" "$xml/xcs.c" "$xml/random_getentropy.c" \
        "$z/contrib/minizip/zip.c" "$z/contrib/minizip/unzip.c" "$z/contrib/minizip/ioapi.c" \
        "$adapters/sharedstrings_posix.c" "$dir/write.c" "$here/port_xlsx.c"; do
    build "$src" -Dstr_replace=nc_xlsx_str_replace -DXML_STATIC -DHAVE_GETENTROPY -include "$self/entropy.h" -DBUILD_XLSXIO_STATIC -DBUILD_XLSXIO -DUSE_MINIZIP \
        -DUSE_FILE32API -DNOCRYPT -DNOUNCRYPT -I"$dir" -I"$here" -I"$xml" -I"$z" -I"$z/contrib" \
        -I"$adapters" -I"$vendor/xlsxio/include" -I"$vendor/xlsxio/lib"
done
build "$self/compare.c"
build "$native/audio_edit/port_audio_edit.c" -DMA_NO_RUNTIME_LINKING -I"$vendor/miniaudio" -I"$vendor/dr_libs"
build "$native/photo/port_photo.c" -I"$vendor/stb"
# The DOS scheduler detaches a worker by its handle. Like the TinyCC
# terminal, the photo worker shares a codec with the QR and PDF readers.
sed -e 's/defined(__TINYC__) \&\& defined(NC_IMAGE_TERMINAL)/defined(__DJGPP__)/' \
    -e 's/!pthread_attr_setdetachstate(\&attr, PTHREAD_CREATE_DETACHED)/!pthread_attr_setstacksize(\&attr, 2u * 1024 * 1024)/' \
    -e '/^    pthread_attr_destroy/i\    if (ok) pthread_detach(thread);
' "$native/photo/port_photo_job.c" > "$dir/port_photo_job.c"
build "$dir/port_photo_job.c" -I"$self/../../threads" -I"$native/photo"
for src in "$vendor/kissfft/kiss_fft.c" "$vendor/kissfft/kiss_fftr.c"; do
    build "$src" -Dkiss_fft_scalar=double -I"$vendor/kissfft"
done
for src in "$vendor"/libvterm/src/*.c; do build "$src" -I"$vendor/libvterm/include"; done
for src in "$vendor/miniz/miniz.c" "$vendor/miniz/miniz_tinfl.c" "$vendor/miniz/miniz_zip.c"; do
    build "$src" -DMINIZ_NO_DEFLATE_APIS -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES
done
for src in "$vendor/decnumber/decNumber.c" "$vendor/decnumber/decContext.c"; do build "$src" -DDECNUMDIGITS=34; done
build "$vendor/geodesic/src/geodesic.c" -include "$self/geo.h"
build "$vendor/xxhash/xxhash.c" -DXXH_NO_XXH3
for src in "$vendor/md4c/src/md4c.c" \
    "$vendor/qrcodegen/c/qrcodegen.c" "$vendor"/quirc/lib/*.c "$vendor/cjson/cJSON.c"; do build "$src"; done
"$ar" rcs "$dir/local.a" "$dir/obj"/*.o
mv "$dir/local.a" "$dir/cflags" "$dir/libs" "$out/"
