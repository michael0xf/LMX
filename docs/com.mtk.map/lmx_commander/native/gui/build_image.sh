#!/bin/sh
# Build only the graphical Commander's image codecs. No changes to vendored sources.
set -eu
. "$(dirname "$0")/../build_options.sh"
require_graphics
[ "$#" = 1 ] || { echo "usage: sh build_image.sh OUT" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../.." && pwd)
vendor=$root/third_party/lmx_c99_compact/vendor
webp=$vendor/libwebp
mkdir -p "$1"
out=$(cd "$1" && pwd)
dir=$(mktemp -d "$out/.image.XXXXXXXX")
trap 'rm -rf "$dir"' EXIT
trap 'exit 1' INT TERM HUP
mkdir -p "$dir/src/webp"
# Portable C decoder, no architecture-specific object files or helper threads.
echo '/* No WEBP_HAVE_* or WEBP_USE_THREAD. */' >"$dir/src/webp/config.h"
libs=-lm
host=$(uname -s)
compiler=${PLATFORM_CC:-cc}
case ${IMAGE_TARGET:-$host} in
    Darwin) name=libnc_image.dylib; mode="-dynamiclib -fPIC -fvisibility=hidden -Wl,-install_name,@loader_path/libnc_image.dylib" ;;
    win|MINGW*|MSYS*|CYGWIN*) # The Win64 TinyCC build produced incorrect JPEG pixels.
        # MinGW POSIX can pull a separate libwinpthread-1.dll through
        # libgcc's thread-local storage. Keep compiler support in this DLL.
        name=nc_image.dll; mode="-m64 -shared -static -static-libgcc"
        case $host in
            MINGW*|MSYS*|CYGWIN*) compiler=${PLATFORM_CC:-gcc} ;;
            *) compiler=${PLATFORM_CC:-x86_64-w64-mingw32-gcc} ;;
        esac
        case $("$compiler" -dumpmachine) in
            x86_64*mingw*) ;;
            *) echo 'nc_image.dll needs MinGW-w64 GCC for Windows x64' >&2; exit 2 ;;
        esac ;;
    Linux) name=libnc_image.so; mode="-shared -fPIC -fvisibility=hidden -Wl,-z,defs -Wl,-soname,libnc_image.so" ;;
    *) echo "unsupported target" >&2; exit 2 ;;
esac
. "$here/image_sources.sh"
# Only a platform distribution shipping these libraries needs this option.
case ${NC_SYSTEM_RENDERERS:-0} in
    0) ;;
    1) test "$name" = libnc_image.so || exit 2
       set -- "$@" -DNC_SYSTEM_RENDERERS
       libs="$libs -ldl" ;;
    *) echo "NC_SYSTEM_RENDERERS must be 0 or 1" >&2; exit 2 ;;
esac
# image.c includes src/utils/utils.c with the same heap limits as stb_image.
"$compiler" -std=c99 -Os -DNDEBUG $mode ${IMAGE_CFLAGS:-} \
    -DHAVE_CONFIG_H -DWEBP_EXTERN=extern -I"$dir" -I"$webp" \
    -I"$vendor/qoi" -I"$vendor/stb" -I"$vendor/miniz" \
    -DMINIZ_NO_ARCHIVE_APIS -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES \
    "$@" $libs -o "$dir/$name"
mv "$dir/$name" "$out/$name"
cp "$vendor/yxml/COPYING" "$out/yxml-COPYING.txt"
cp "$vendor/qoi/LICENSE" "$out/qoi-LICENSE.txt"
cp "$vendor/msf_gif/LICENSE_NOTICE.txt" "$out/msf_gif-LICENSE.txt"
cp "$vendor/stb/LICENSE" "$out/stb-LICENSE.txt"
cp "$vendor/miniz/LICENSE" "$out/miniz-LICENSE.txt"
cp "$webp/COPYING" "$out/libwebp-COPYING.txt"
cp "$webp/PATENTS" "$out/libwebp-PATENTS.txt"
echo "built $out/$name"
