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
