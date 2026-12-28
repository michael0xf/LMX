# PDFio 1.6.6 only accepts a pathname. Adapt its private reader in the
# temporary build directory. Neither source PDFs nor raster data go to disk.
nc_p=$vendor/pdfio
nc_d=$dir/pdfio
mkdir -p "$nc_d"
cp "$nc_p"/pdfio-*.h "$nc_p/ttf.h" "$nc_d/"
sed 's/visibility("default")/visibility("hidden")/g' "$nc_p/pdfio.h" >"$nc_d/pdfio.h"
{
    echo '#define _DEFAULT_SOURCE 1'
    echo '#define _DARWIN_C_SOURCE 1'
    sed -e 's/visibility("default")/visibility("hidden")/g' \
        -e '/\*error_data;.*Data for error callback/a\
  const unsigned char *nc_data;\
  size_t nc_size, nc_pos;' \
        -e '/^#endif .*PDFIO_PRIVATE_H/i\
#include "image_pdfio.h"' "$nc_p/pdfio-private.h"
} >"$nc_d/pdfio-private.h"
# A read handle owns the cursor, not the bytes. The negative descriptor
# prevents pdfioFileClose from trying to close a system file.
sed 's/if ((pdf->fd = open(filename, O_RDONLY | O_BINARY)) < 0)/if (!nc_pdfio_attach(pdf))/' \
    "$nc_p/pdfio-file.c" >"$nc_d/pdfio-file.c"
sed -e 's/read(pdf->fd, /nc_pdfio_read(pdf, /g' \
    -e 's/lseek(pdf->fd, /nc_pdfio_seek(pdf, /g' \
    "$nc_p/pdfio-common.c" >"$nc_d/pdfio-common.c"
# Refuse a new upstream I/O layout until its memory port has been checked.
grep -q 'if (!nc_pdfio_attach(pdf))' "$nc_d/pdfio-file.c"
test "$(grep -c 'nc_pdfio_read(pdf,' "$nc_d/pdfio-common.c")" = 2
test "$(grep -c 'nc_pdfio_seek(pdf,' "$nc_d/pdfio-common.c")" = 2
for nc_u in aes array content crypto dict md5 object page rc4 sha256 stream string token value; do
    cp "$nc_p/pdfio-$nc_u.c" "$nc_d/"
done
# Only the PDFio API reachable from image.c is needed in the shared object.
{ echo '#define _DEFAULT_SOURCE 1'; cat "$nc_p/ttf.c"; } >"$nc_d/ttf.c"
set -- "$@" "-I$nc_d" "-I$here" -ffunction-sections -fdata-sections "$nc_d"/pdfio-*.c "$nc_d/ttf.c"
case $name in
    *.dylib) set -- "$@" -Wl,-dead_strip ;;
    *.dll)   libs="$libs -lbcrypt"; set -- "$@" -Wl,--gc-sections ;;
    *)       set -- "$@" -Wl,--gc-sections ;;
esac
cp "$nc_p/LICENSE" "$out/pdfio-LICENSE.txt"
cp "$nc_p/NOTICE" "$out/pdfio-NOTICE.txt"
unset nc_p nc_d nc_u
