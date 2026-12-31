#!/bin/sh
# Cross-compile the translated Full or Compact Commander or the SDK loader for one Android ABI.
set -eu
[ "$#" = 3 ] || { echo "usage: sh build-native.sh full|compact|loader ABI WORK" >&2; exit 2; }
product=$1
abi=$2
work=$3
root=$(cd "$(dirname "$0")/../../../../.." && pwd)
here=$root/docs/com.mtk.map/lmx_commander/native
android=$here/android
vendor=$root/third_party/lmx_c99_compact/vendor
lib=$root/lmx-dev/libraries
ndk=${ANDROID_NDK:-/home/mtk/.local/opt/android-ndk}
api=${ANDROID_API:-30}
case $abi in
    x86_64) cc=$ndk/toolchains/llvm/prebuilt/linux-x86_64/bin/x86_64-linux-android$api-clang ;;
    arm64-v8a|arm64) abi=arm64-v8a; cc=$ndk/toolchains/llvm/prebuilt/linux-x86_64/bin/aarch64-linux-android$api-clang ;;
    *) echo "unsupported ABI $abi" >&2; exit 2 ;;
esac
[ -x "$cc" ] || { echo "missing compiler $cc" >&2; exit 2; }
export ANDROID_REAL_CC=$cc
cc=$android/android-cc.sh
chmod +x "$cc"
mkdir -p "$work"
work=$(cd "$work" && pwd)
out=$work/$product-$abi
rm -rf "$out"
mkdir -p "$out"

compile_sources() {
    dest=$1
    shift
    mkdir -p "$dest"
    i=0
    for source in "$@"; do
        i=$((i+1))
        "$cc" $vf ${inc:-} -std=c99 -c -o "$dest/$i.o" "$source"
    done
}

if [ "$product" = loader ]; then
    stage=${LOADER_STAGE:-/tmp/lmx-android-loader}
    [ -s "$stage/embedded.c" ] || { echo "translate the compact loader first" >&2; exit 2; }
    CC="$cc" TARGET=linux LMX_CHAT=0 sh "$lib/install/https/build.sh" "$out/https"
    vf="-fPIC -Os -D_GNU_SOURCE -DMINIZ_NO_DEFLATE_APIS -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES -I$stage -I$android -I$out/https -I$lib/install -I$lib/install/https -I$lib/crypto/include -I$lib/crypto/include/sodium -I$vendor/libsodium/src/libsodium/include -I$vendor/libsodium/src/libsodium/include/sodium -I$vendor/curl/include -I$vendor/mbedtls/include -I$vendor/miniz -DCURL_STATICLIB -DCONFIGURED=1 -DHAVE_MMAP=1 -DHAVE_MPROTECT=1 -DHAVE_MLOCK=1 -DHAVE_SYS_MMAN_H=1 -DHAVE_POSIX_MEMALIGN=1 -DHAVE_SYSCONF=1 -DHAVE_PTHREAD=1"
    set --
    while IFS= read -r source; do
        case $source in ''|\#*) continue ;; esac
        set -- "$@" "$vendor/$source"
    done <<EOF
$(sed '/^#/d;/^$/d' "$lib/crypto/crypto.sources")
$(sed '/^#/d;/^$/d' "$lib/install/install.sources")
EOF
    compile_sources "$out/obj" "$@" "$vendor/miniz/miniz.c" "$vendor/miniz/miniz_tinfl.c" "$vendor/miniz/miniz_zip.c"
    cp "$stage/embedded.c" "$out/embedded.c"
    "$cc" $vf -std=c99 -Dmain=lmx_loader_main -Dreadlink=nc_android_readlink -c -o "$out/embedded.o" "$out/embedded.c"
    "$cc" $vf -std=c99 -c -o "$out/compact_jni.o" "$android/compact_jni.c"
    "$cc" -shared -fPIC -o "$out/libmain.so" "$out/compact_jni.o" "$out/embedded.o" "$out"/obj/*.o "$out/https/https.a" -lm -ldl
    dest=$android/app/src/loader/jniLibs/$abi
    mkdir -p "$dest"
    cp "$out/libmain.so" "$dest/libmain.so"
    echo "built SDK loader $abi"
    exit 0
fi

case $product in
    full) stage=${FULL_STAGE:-/tmp/lmx-android-full/stage} ;;
    compact) stage=${COMPACT_STAGE:-/tmp/lmx-android-compact/stage} ;;
    *) echo "product must be full, compact or loader" >&2; exit 2 ;;
esac
[ -s "$stage/product/lmx.c" ] && [ -s "$stage/product/lmx.lmx" ] || { echo "translate Commander first" >&2; exit 2; }

CC="$cc" TARGET=linux LMX_CHAT=1 sh "$lib/install/https/build.sh" "$out/https"
CC="$cc" sh "$here/ssh_build.sh" "$vendor" "$out/ssh" linux "$lib/install/https"
CC="$cc" sh "$here/tables/build.sh" "$vendor" "$out/tables" linux
PLATFORM_CC="$cc" IMAGE_TARGET=Linux IMAGE_CFLAGS="-D_GNU_SOURCE -include sys/random.h" sh "$here/gui/build_image.sh" "$out"

vf="-fPIC -Os -D_GNU_SOURCE -DMINIZ_NO_DEFLATE_APIS -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES -DNC_GUI -DNC_AUDIO -DNC_PHOTO_WEBP -DMA_NO_AAUDIO -DMA_NO_RUNTIME_LINKING -DLIBSSH2_STATIC -DBUILD_XLSXIO_STATIC -DXML_STATIC -DDECNUMDIGITS=34 -Dkiss_fft_scalar=double -DCURL_STATICLIB -DCONFIGURED=1 -DHAVE_MMAP=1 -DHAVE_MPROTECT=1 -DHAVE_MLOCK=1 -DHAVE_SYS_MMAN_H=1 -DHAVE_POSIX_MEMALIGN=1 -DHAVE_SYSCONF=1 -DHAVE_PTHREAD=1 -DHAVE_MADVISE=1"
inc="-I$stage -I$android -I$out/https -I$out/prepared/dyad -I$here -I$here/gui -I$here/tables -I$here/panels -I$here/photo -I$here/pdf -I$here/qr -I$here/gps -I$here/audio_edit -I$android/generated -I$lib/db -I$lib/install -I$lib/install/https -I$lib/crypto/include -I$lib/crypto/include/sodium -I$vendor/libsodium/src/libsodium/include -I$vendor/libsodium/src/libsodium/include/sodium -I$vendor/cjson -I$vendor/miniz -I$vendor/decnumber -I$vendor/sqlite3 -I$vendor/mbedtls/include -I$vendor/curl/include -I$vendor/xlsxio/include -I$vendor/miniaudio -I$vendor/dr_libs -I$vendor/kissfft -I$vendor/geodesic/src -I$vendor/expat/lib -I$vendor/xxhash -I$vendor/md4c/src -I$vendor/jsmn -I$vendor/qrcodegen/c -I$vendor/quirc/lib -I$vendor/stb -I$vendor/libvterm/include -I$vendor/libvterm/src -I$vendor/sdl3/include -I$vendor/llhttp/include -I$vendor/dyad/src -I$out/ssh/include -I$out/tables -I$root/docs/com.mtk.map/http/app"

mkdir -p "$out/prepared"
: > "$out/rows"
. "$root/tools/lmx_dev/packages.sh"
LMX_LIBRARIES=$vendor
packages_machine() { printf '%s' linux; }
# packages_write uses grep -c, which returns 1 for a zero count. Keep
# set -e from treating that as a failed package row.
set +e
packages_write "$root/docs/com.mtk.map/http/app" http "$out/rows"
pkg_status=$?
for pkg in db crypto install; do
    packages_write "$lib/$pkg" "$pkg" "$out/rows" || pkg_status=$?
done
set -e
[ "$pkg_status" = 0 ] || exit 2
sh "$root/docs/com.mtk.map/http/app/prepare.sh" "$vendor" "$out/prepared/dyad" "$out/rows"

sound_flags="-I$vendor/miniaudio -DNC_AUDIO"
"$cc" $vf $inc $sound_flags -std=c99 -c "$here/audio_edit/port_audio_edit.c" -o "$out/audio_edit.o"
"$cc" $vf $inc -std=c99 -Dkiss_fft_scalar=double -c "$vendor/kissfft/kiss_fft.c" -o "$out/kiss_fft.o"
"$cc" $vf $inc -std=c99 -Dkiss_fft_scalar=double -c "$vendor/kissfft/kiss_fftr.c" -o "$out/kiss_fftr.o"
"$cc" $vf $inc -std=c99 -c "$vendor/geodesic/src/geodesic.c" -o "$out/geodesic.o"
"$cc" $vf $inc -std=c99 -I"$vendor/stb" -c "$here/photo/port_photo.c" -o "$out/port_photo.o"
"$cc" $vf $inc -std=c99 -I"$vendor/stb" -c "$here/photo/port_photo_job.c" -o "$out/port_photo_job.o"

set -- "$vendor/xxhash/xxhash.c" "$vendor/md4c/src/md4c.c" \
    "$vendor/qrcodegen/c/qrcodegen.c" "$vendor/quirc/lib/quirc.c" \
    "$vendor/quirc/lib/identify.c" "$vendor/quirc/lib/decode.c" "$vendor/quirc/lib/version_db.c" \
    "$lib/db/page.c" "$lib/db/navigator.c" "$lib/db/rows.c" "$lib/db/transfer.c" \
    "$vendor/cjson/cJSON.c" "$vendor/decnumber/decNumber.c" "$vendor/decnumber/decContext.c" \
    "$vendor/miniz/miniz.c" "$vendor/miniz/miniz_tinfl.c" "$vendor/miniz/miniz_zip.c"
while IFS= read -r source; do
    case $source in ''|\#*) continue ;; esac
    set -- "$@" "$vendor/$source"
done <<EOF
$(sed '/^#/d;/^$/d' "$lib/crypto/crypto.sources")
$(sed '/^#/d;/^$/d' "$lib/install/install.sources")
EOF
# HTTP sources after Dyad preparation.
set -- "$@" "$vendor/llhttp/src/api.c" "$vendor/llhttp/src/http.c" "$vendor/llhttp/src/llhttp.c" "$out/prepared/dyad/dyad.c"
if [ "$product" = compact ] && ! grep -Fq '#include <lmx_sqlite3.c>' "$stage/product/lmx.c"; then
    set -- "$@" "$vendor/sqlite3/lmx_sqlite3.c"
fi
compile_sources "$out/obj" "$@"

for source in "$vendor"/libvterm/src/*.c; do
    "$cc" $vf -std=c99 -I"$vendor/libvterm/include" -I"$vendor/libvterm/src" -c "$source" -o "$out/obj/vterm-$(basename "$source" .c).o"
done

"$cc" $vf $inc -std=c99 -DNC_FONT_BUILD -I"$vendor/sdl3/include" -c "$android/font_android.c" -o "$out/font_android.o"
"$cc" $vf $inc -std=c99 -c "$here/gui/port_sdl.c" -o "$out/port_sdl.o"
"$cc" $vf $inc -std=c99 -DMINIZ_NO_DEFLATE_APIS -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES \
    -Dmain=nc_commander_main -Dreadlink=nc_android_readlink -c "$stage/product/lmx.c" -o "$out/lmx.o"
"$cc" $vf $inc -std=c99 -I"$vendor/sdl3/include" -c "$android/android_entry.c" -o "$out/android_entry.o"

"$cc" -shared -fPIC -Wl,--no-undefined -o "$out/libmain.so" \
    "$out/android_entry.o" "$out/lmx.o" "$out/port_sdl.o" "$out/font_android.o" \
    "$out/audio_edit.o" "$out/kiss_fft.o" "$out/kiss_fftr.o" "$out/geodesic.o" \
    "$out/port_photo.o" "$out/port_photo_job.o" \
    "$out"/obj/*.o "$out"/ssh/*.o "$out"/tables/*.o "$out/https/https.a" \
    -L"$out" -L"$android/app/src/main/jniLibs/$abi" -lSDL3 -lnc_image -landroid -llog -lOpenSLES -lm -ldl

jni=$android/app/src/$product/jniLibs/$abi
assets=$android/app/src/$product/assets
mkdir -p "$jni" "$assets"
cp "$out/libmain.so" "$jni/libmain.so"
cp "$out/libnc_image.so" "$jni/libnc_image.so"
cp "$android/app/src/main/jniLibs/$abi/libSDL3.so" "$jni/libSDL3.so"
cp "$android/app/src/main/jniLibs/$abi/libc++_shared.so" "$jni/libc++_shared.so"
cp "$stage/product/lmx.lmx" "$assets/lmx.lmx"
cp "$here/gui/GLYPHS-LICENSE.txt" "$assets/GLYPHS-LICENSE.txt"
echo "built $product $abi"
