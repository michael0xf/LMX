#!/bin/sh
# One static Commander library per ABI. An adapter supplies toolchain,
# device options and private header fixes, never a second package list.
set -eu
[ "$#" = 2 ] || { echo "usage: build.sh TARGET_ADAPTER OUT" >&2; exit 2; }
common=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$common/../../.." && pwd -P)
native=$root/docs/com.mtk.map/lmx_commander/native
vendor=${LMX_LIBRARIES:-$root/third_party/lmx_c99_compact/vendor}
adapter=$(cd "$(dirname "$1")" && pwd -P)
mkdir -p "$2"
out=$(cd "$2" && pwd -P)
dir=$(mktemp -d "$out/.local.XXXXXXXX")
trap 'rm -rf "$dir"' EXIT
trap 'exit 1' HUP INT TERM
export LC_ALL=C
mkdir "$dir/obj"
. "$1"
# Keep codec and reader macros private to their translation units. Consumers
# of the miniz interfaces must not define the zlib aliases.
miniz="-DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES"
cat > "$dir/cflags" <<FLAGS
-I$vendor/libvterm/include -I$vendor/decnumber -DDECNUMDIGITS=34 -I$vendor/cjson -I$vendor/miniz $miniz -I$vendor/xlsxio/include -DBUILD_XLSXIO_STATIC -I$native/tables -I$native/panels -I$vendor/geodesic/src -I$vendor/expat/lib -DXML_STATIC -I$vendor/xxhash -I$vendor/md4c/src -I$vendor/jsmn -I$vendor/qrcodegen/c -I$vendor/quirc/lib -I$vendor/kissfft -Dkiss_fft_scalar=double $audio_flags
FLAGS
echo "$out/local.a -lm" > "$dir/libs"

build() {
    source_file=$1
    shift
    unit=${source_file##*/}
    case "$source_file" in "$vendor/libwebp/"*) unit=webp_$unit ;; esac
    obj=$dir/obj/${unit%.c}.o
    [ ! -e "$obj" ] || { echo "Duplicate object $unit" >&2; exit 1; }
    "$cc" $abi_flags -std=gnu99 -Os -DNDEBUG -Wno-attributes -Werror=implicit-function-declaration \
        "$@" -c "$source_file" -o "$obj"
}

# The desktop and static ports share the source manifest, allocator and
# upstream patches. No architecture-specific WebP workers are enabled.
here=$native/gui
name=terminal
libs=
webp=$vendor/libwebp
mkdir -p "$dir/src/webp"
echo '/* Portable C, without SIMD or worker threads. */' > "$dir/src/webp/config.h"
. "$here/image_sources.sh"
prepare_images
# Collect include flags from the manifest before compiling its first unit.
includes=
for arg do
    case $arg in -I*) includes="$includes $arg" ;; esac
done
for src do
    case $src in
        "$here/image.c") src=$dir/image.c ;;
        "$vendor/miniz/miniz.c"|"$vendor/miniz/miniz_tinfl.c") continue ;;
        "$vendor/zlib/"*) use_zlib_source "${src##*/}" || continue ;;
        *.c) ;;
        *) continue ;;
    esac
    build "$src" $image_flags -DHAVE_CONFIG_H -DWEBP_EXTERN=extern \
        -I"$dir" -I"$webp" -I"$vendor/stb" -I"$vendor/qoi" -I"$vendor/miniz" $includes \
        -fno-strict-aliasing -DMINIZ_NO_ARCHIVE_APIS -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES
done

here=$native/tables
dest=$dir
set -- $table_flags
. "$here/sources.sh"
build "$native/audio_edit/port_audio_edit.c" $audio_flags -I"$vendor/miniaudio" -I"$vendor/dr_libs"
build "$native/photo/port_photo.c" $photo_flags -I"$vendor/stb"
build_photo_worker
for src in "$vendor/kissfft/kiss_fft.c" "$vendor/kissfft/kiss_fftr.c"; do
    build "$src" -Dkiss_fft_scalar=double -I"$vendor/kissfft"
done
for src in "$vendor"/libvterm/src/*.c; do build "$src" -I"$vendor/libvterm/include"; done
for src in "$vendor/miniz/miniz.c" "$vendor/miniz/miniz_tinfl.c" "$vendor/miniz/miniz_zip.c"; do
    build "$src" $miniz
done
for src in "$vendor/decnumber/decNumber.c" "$vendor/decnumber/decContext.c"; do build "$src" -DDECNUMDIGITS=34; done
build "$vendor/geodesic/src/geodesic.c" $geo_flags
# DJGPP COFF permits at most 16-byte alignment for static data.
# Only adjust the optional cache-line alignment in a private source copy.
if "$cc" $abi_flags -dM -E -x c /dev/null | grep -q '^#define __DJGPP__ '; then
    mkdir "$dir/xxhash"
    cp "$vendor/xxhash/xxhash.c" "$dir/xxhash/"
    sed 's/^XXH_ALIGN(64) static const xxh_u8 XXH3_kSecret/XXH_ALIGN(16) static const xxh_u8 XXH3_kSecret/' \
        "$vendor/xxhash/xxhash.h" > "$dir/xxhash/xxhash.h"
    build "$dir/xxhash/xxhash.c"
else
    build "$vendor/xxhash/xxhash.c"
fi
for src in "$vendor/md4c/src/md4c.c" "$vendor/qrcodegen/c/qrcodegen.c" \
           "$vendor"/quirc/lib/*.c "$vendor/cjson/cJSON.c"; do build "$src"; done
build_platform
"$ar" rcs "$dir/local.a" "$dir/obj"/*.o
"$ar" t "$dir/local.a" > "$dir/members"
sh "$common/notices.sh" "$dir" "$out"
mv "$dir/local.a" "$dir/cflags" "$dir/libs" "$dir/members" "$out/"
