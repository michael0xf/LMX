#!/bin/sh
# Compile the same media ports as native Commander. Keep the image reader's
# private TIFF and PDFio configuration separate from the general C API.
set -eu
[ "$#" = 1 ] || { echo 'usage: sh media.sh WASI_STAGE' >&2; exit 2; }
cfg=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$cfg/../../../../.." && pwd)
native=$root/docs/com.mtk.map/lmx_commander/native
vendor=$root/third_party/lmx_c99_compact/vendor
stage=$(cd "$1" && pwd)
here=$native/gui
webp=$vendor/libwebp
dir=$stage/media
mkdir -p "$dir"
out=$dir
name=commander.wasm
libs=
. "$here/image_sources.sh"
# libtiff in the WASI SDK uses a 64-bit tmsize_t, including its callback ABI.
sed 's/^#define TIFF_SSIZE_T ptrdiff_t$/#define TIFF_SSIZE_T int64_t/' "$dir/tiff/tiffconf.h" > "$dir/tiff/wasi.h"
mv "$dir/tiff/wasi.h" "$dir/tiff/tiffconf.h"
grep -qx "#define TIFF_SSIZE_T int64_t" "$dir/tiff/tiffconf.h"

compile() {
    "${ZIG:-zig}" cc -target wasm32-wasi -std=gnu99 "${OPT:--O0}" -g0 -fno-lto \
        -fno-sanitize=undefined -Wno-everything -Werror=implicit-function-declaration \
        -D_GNU_SOURCE -D_WASI_EMULATED_SIGNAL -D_WASI_EMULATED_MMAN \
        -D_WASI_EMULATED_PROCESS_CLOCKS -D_WASI_EMULATED_GETPID \
        -Dpthread_create=lmx_pthread_create -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES \
        -include "$cfg/include/host.h" -I"$cfg/tty" -I"$dir/tiff" -I"$dir/pdfio" -I"$dir" \
        -I"$here" -I"$vendor/libtiff/libtiff" -I"$vendor/yxml" -I"$vendor/zlib" \
        -I"$vendor/stb" -I"$vendor/qoi" -I"$vendor/miniz" -I"$vendor/dr_libs" \
        -I"$vendor/miniaudio" -I"$webp" -c "$@"
}

# The general PDFio archive opens a pathname. Commander supplies document
# bytes and owns the cursor and allocation budget in its private reader.
python3 - "$dir/pdfio/pdfio-crypto.c" <<'PYCODE'
from pathlib import Path
import sys
src = Path(sys.argv[1])
text = src.read_text()
start = text.index("#ifdef __APPLE__", text.index("void\n_pdfioCryptoMakeRandom"))
end = text.index("#endif // __APPLE__", start) + len("#endif // __APPLE__")
src.write_text(text[:start] + "  arc4random_buf(buffer, bytes);" + text[end:])
PYCODE
for unit in "$dir/pdfio/"*.c; do
    compile -DHAVE_TIMEGM=1 "$unit" -o "${unit%.c}.o"
done

for view in terminal window; do
    dest=$stage/$view/media
    mkdir -p "$dest"
    if [ "$view" = terminal ]; then
        set -- -DNC_IMAGE_TERMINAL -DMA_NO_RUNTIME_LINKING
    else
        set -- -DNC_AUDIO -DNC_PHOTO_WEBP
    fi
    for f in photo/port_photo photo/port_photo_job audio_edit/port_audio_edit gui/image; do
        compile "$@" "$native/$f.c" -o "$dest/${f##*/}.o"
    done
done
