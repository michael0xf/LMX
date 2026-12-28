# Sourced by build_image.sh. Use the collection's C99 codecs for TIFF,
# including the bundled zlib for Deflate, with memory I/O only. The private
# configuration needs no target binaries, C++ compiler or installed headers.
mkdir -p "$dir/tiff"
cat >"$dir/tiff/tiffconf.h" <<'EOF'
#ifndef _TIFFCONF_
#define _TIFFCONF_
#include <stddef.h>
#include <stdint.h>
#include <inttypes.h>
#define TIFF_INT8_T int8_t
#define TIFF_INT16_T int16_t
#define TIFF_INT32_T int32_t
#define TIFF_INT64_T int64_t
#define TIFF_UINT8_T uint8_t
#define TIFF_UINT16_T uint16_t
#define TIFF_UINT32_T uint32_t
#define TIFF_UINT64_T uint64_t
#define TIFF_SSIZE_T ptrdiff_t
#define HAVE_IEEEFP 1
#if defined(__BYTE_ORDER__) && __BYTE_ORDER__ == __ORDER_BIG_ENDIAN__
#define HOST_BIGENDIAN 1
#else
#define HOST_BIGENDIAN 0
#endif
#define HOST_FILLORDER FILLORDER_LSB2MSB
#define CCITT_SUPPORT 1
#define LZW_SUPPORT 1
#define PACKBITS_SUPPORT 1
#define ZIP_SUPPORT 1
#define LOGLUV_SUPPORT 1
#define NEXT_SUPPORT 1
#define THUNDER_SUPPORT 1
#define STRIPCHOP_DEFAULT TIFF_STRIPCHOP
#define SUBIFD_SUPPORT 1
#define DEFAULT_EXTRASAMPLE_AS_ALPHA 1
#define COLORIMETRY_SUPPORT 1
#define YCBCR_SUPPORT 1
#define CMYK_SUPPORT 1
#define ICC_SUPPORT 1
#define PHOTOSHOP_SUPPORT 1
#define IPTC_SUPPORT 1
#endif
EOF
cat >"$dir/tiff/tif_config.h" <<'EOF'
#include "tiffconf.h"
#define WORDS_BIGENDIAN HOST_BIGENDIAN
#if SIZE_MAX == UINT64_MAX
#define SIZEOF_SIZE_T 8
#else
#define SIZEOF_SIZE_T 4
#endif
#define HAVE_ASSERT_H 1
#define HAVE_FCNTL_H 1
#define HAVE_SYS_TYPES_H 1
#define HAVE_STRINGS_H 1
#define CHUNKY_STRIP_READ_SUPPORT 1
#define STRIP_SIZE_DEFAULT 8192
#define TIFF_MAX_DIR_COUNT 4096
#define TIFF_SIZE_FORMAT PRIuPTR
#define TIFF_SSIZE_FORMAT PRIdPTR
EOF
set -- "$@" "-I$dir/tiff" "-I$vendor/libtiff/libtiff" "-I$vendor/zlib"
for nc_tif_unit in aux close codec color compress dir dirinfo dirread dirwrite \
        dumpmode error extension fax3 fax3sm flush getimage hash_set luv lzw \
        next open packbits predict print read strip swab thunder tile version \
        warning write zip; do
    set -- "$@" "$vendor/libtiff/libtiff/tif_$nc_tif_unit.c"
done
for nc_tif_unit in adler32 crc32 deflate inffast inflate inftrees trees zutil; do
    set -- "$@" "$vendor/zlib/$nc_tif_unit.c"
done
unset nc_tif_unit
cp "$vendor/libtiff/LICENSE.md" "$out/libtiff-LICENSE.md"
cp "$vendor/zlib/LICENSE" "$out/zlib-LICENSE.txt"
