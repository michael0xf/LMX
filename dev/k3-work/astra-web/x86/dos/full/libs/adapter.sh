# DJGPP adapter for lmx-dev/libraries/commander/build.sh.
cc=${DOS_CC:-i586-pc-msdosdjgpp-gcc}
ar=${DOS_AR:-$("$cc" -print-prog-name=ar)}
if ! "$ar" --version >/dev/null 2>&1; then ar=ar; fi
abi_flags=-march=i386
audio_flags=-DMA_NO_RUNTIME_LINKING
photo_flags=
geo_flags="-include $adapter/geo.h"
entropy=random_getentropy
table_flags="-Dstr_replace=nc_xlsx_str_replace -DHAVE_GETENTROPY -include $adapter/entropy.h -DUSE_FILE32API"
# Watt-32 contains its own zlib tables. Keep both implementations local.
image_flags="-DHAVE_TM_GMTOFF -Dinflate_fast=nc_inflate_fast -Dinflate_table=nc_inflate_table -Dinflate_copyright=nc_inflate_copyright"
prepare_images() {
    sed 's/defined(__TINYC__) \&\& defined(NC_IMAGE_TERMINAL)/defined(__DJGPP__)/' "$here/image.c" > "$dir/image.c"
    # uint32_t is unsigned long in DJGPP.
    sed 's/Oriented(t, w, h, dst,/Oriented(t, w, h, (uint32_t *)dst,/' "$here/image_tiff.h" > "$dir/image_tiff.h"
    sed -i '/^# *define O_BINARY/d' "$dir/pdfio/pdfio-private.h" "$dir/pdfio/ttf.c"
    sed -i '/^#ifndef _WIN32 .*off_t/s/^#ifndef _WIN32/#if !defined(__DJGPP__) \&\& !defined(_WIN32)/' "$dir/pdfio/pdfio-file.c"
}
use_zlib_source() { return 0; }
build_photo_worker() {
    # The DOS scheduler detaches a worker by handle and needs an explicit stack.
    sed -e 's/defined(__TINYC__) \&\& defined(NC_IMAGE_TERMINAL)/defined(__DJGPP__)/' \
        -e 's/!pthread_attr_setdetachstate(\&attr, PTHREAD_CREATE_DETACHED)/!pthread_attr_setstacksize(\&attr, 2u * 1024 * 1024)/' \
        -e '/^    pthread_attr_destroy/i\    if (ok) pthread_detach(thread);
' "$native/photo/port_photo_job.c" > "$dir/port_photo_job.c"
    build "$dir/port_photo_job.c" -I"$adapter/../../threads" -I"$native/photo"
}
build_platform() {
    build "$adapter/compare.c"
    for src in "$vendor/zlib/compress.c" "$vendor/zlib/uncompr.c"; do build "$src" -I"$vendor/zlib"; done
}
