# NT i686 adapter for lmx-dev/libraries/commander/build.sh.
cc=$adapter/cc.sh
ar=${WINDOWS_AR:-i686-w64-mingw32-ar}
abi_flags=
# Keep rate and channel conversion available without a playback device.
audio_flags=-DMA_NO_RUNTIME_LINKING
photo_flags=-DNC_IMAGE_TERMINAL
geo_flags=
image_flags=
entropy=random_rand_s
table_flags="-U_WIN32_WINNT -D_WIN32_WINNT=0x0601 -DWIN32_LEAN_AND_MEAN -D_FILE_OFFSET_BITS=64 -D_LARGEFILE64_SOURCE=1"
prepare_images() {
    # The i686 CRT has its own ssize_t. GDI uses the in-memory PDF
    # reader and its allocation limits, without a Win64 DLL entry point.
    sed -i '/^typedef __int64 ssize_t;/d' "$dir/pdfio/pdfio.h" "$dir/pdfio/ttf.c"
    sed '/^#define NC_IMAGE_BUILD$/d' "$here/image.c" > "$dir/image.c"
    cat >> "$dir/image.c" <<'EOF'
pdfio_file_t *nt_pdf_open(const unsigned char *src,int n) {
    return nc_pdfio_open(src,n);
}
int nt_pdf_bytes(pdfio_obj_t *obj,int limit,unsigned char **out) {
    return nc_pdf_bytes(obj,limit,out);
}
EOF
    cp "$dir/pdfio/pdfio.h" "$out/pdfio.h"
}
# https.a provides inflate, checksums and zutil.
use_zlib_source() {
    case "$1" in deflate.c|trees.c) return 0 ;; *) return 1 ;; esac
}
build_photo_worker() {
    build "$native/photo/port_photo_job.c" $photo_flags -I"$vendor/stb"
}
build_platform() { :; }
