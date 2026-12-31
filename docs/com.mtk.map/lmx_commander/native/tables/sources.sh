# Caller supplies build(), entropy, here, dest, vendor and target flags in "$@".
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
for source in "$xml"/xmlparse.c "$xml"/xmlrole.c "$xml"/xmltok.c "$xml"/xcs.c "$xml/$entropy.c" \
        "$z"/contrib/minizip/zip.c "$z"/contrib/minizip/unzip.c \
        "$z"/contrib/minizip/ioapi.c "$adapters"/sharedstrings_posix.c "$dest"/write.c "$here"/port_xlsx.c; do
    build "$source" \
        -DXML_STATIC -DBUILD_XLSXIO_STATIC -DBUILD_XLSXIO -DUSE_MINIZIP -DNOCRYPT -DNOUNCRYPT \
        -I"$dest" -I"$here" -I"$xml" -I"$z" -I"$z/contrib" -I"$adapters" \
        -I"$vendor/xlsxio/include" -I"$vendor/xlsxio/lib" "$@"
done
