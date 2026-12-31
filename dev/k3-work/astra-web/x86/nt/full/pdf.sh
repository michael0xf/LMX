#!/bin/bash
# Link the portable GUI codecs directly into the NT executables. Use the
# desktop source list, without the Win64 DLL entry point or host renderers.
set -eu
here=$1/gui
vendor=$2
dir=$3
out=$dir
webp=$vendor/libwebp
name=nc_image.dll
libs=
mkdir -p "$dir/src/webp"
echo '/* Portable C, no WEBP_HAVE_* or WEBP_USE_THREAD. */' > "$dir/src/webp/config.h"
sed -n '/^set -- "\$here\/image.c"/,/^set -- .*yxml\.c"$/p' "$here/build_image.sh" > "$dir/sources.sh"
grep -q 'image_pdfio.sh' "$dir/sources.sh"
grep -q 'yxml.c' "$dir/sources.sh"
. "$dir/sources.sh"
# MinGW i686 supplies its own ssize_t. Only change private build copies.
sed -i '/^typedef __int64 ssize_t;/d' "$dir/pdfio/pdfio.h" "$dir/pdfio/ttf.c"
sed '/^#define NC_IMAGE_BUILD$/d' "$here/image.c" > "$dir/image.c"
# Only the NT document viewer needs access to the bounded in-memory PDF reader.
cat >> "$dir/image.c" <<'EOF'
pdfio_file_t *nt_pdf_open(const unsigned char *src,int n) {
    return nc_pdfio_open(src,n);
}
int nt_pdf_bytes(pdfio_obj_t *obj,int limit,unsigned char **out) {
    return nc_pdf_bytes(obj,limit,out);
}
EOF
flags=(-std=c99 -Os -DNDEBUG -DHAVE_CONFIG_H -DWEBP_EXTERN=extern
       -I"$dir" -I"$webp" -I"$vendor/qoi" -I"$vendor/stb" -I"$vendor/miniz"
       -DMINIZ_NO_ARCHIVE_APIS -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES)
sources=()
for unit do
    case $unit in
        # The common runtime already supplies miniz and zlib.
        "$vendor"/zlib/*.c|"$vendor"/miniz/miniz.c|"$vendor"/miniz/miniz_tinfl.c) continue ;;
        "$here"/image.c) sources+=("$dir/image.c") ;;
        *.c) sources+=("$unit") ;;
        -I*) flags+=("$unit") ;;
    esac
done
for i in "${!sources[@]}"; do
    unit=${sources[i]}
    "$CC" "${flags[@]}" -c "$unit" -o "$dir/$i-${unit##*/}.o"
done
cp "$webp/COPYING" "$dir/libwebp-COPYING.txt"
cp "$webp/PATENTS" "$dir/libwebp-PATENTS.txt"
cp "$vendor/yxml/COPYING" "$dir/yxml-COPYING.txt"
