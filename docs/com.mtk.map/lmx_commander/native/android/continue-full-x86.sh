#!/bin/sh
set -eu
root=/mnt/c/Nyasha_Planet/LMX
here=$root/docs/com.mtk.map/lmx_commander/native
android=$here/android
vendor=$root/third_party/lmx_c99_compact/vendor
lib=$root/lmx-dev/libraries
stage=/tmp/lmx-android-full/stage
out=/tmp/lmx-android-native/full-x86_64
abi=x86_64
export ANDROID_REAL_CC=/home/mtk/.local/opt/android-ndk/toolchains/llvm/prebuilt/linux-x86_64/bin/x86_64-linux-android30-clang
cc=$android/android-cc.sh
vf="-fPIC -Os -D_GNU_SOURCE -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES -DNC_GUI -DNC_AUDIO -DNC_PHOTO_WEBP -DMA_NO_RUNTIME_LINKING -DLIBSSH2_STATIC -DBUILD_XLSXIO_STATIC -DXML_STATIC -DDECNUMDIGITS=34 -Dkiss_fft_scalar=double -DCURL_STATICLIB -DCONFIGURED=1 -DHAVE_MMAP=1 -DHAVE_MPROTECT=1 -DHAVE_MLOCK=1 -DHAVE_SYS_MMAN_H=1 -DHAVE_POSIX_MEMALIGN=1 -DHAVE_SYSCONF=1 -DHAVE_PTHREAD=1 -DHAVE_MADVISE=1"
inc="-I$stage -I$out/https -I$out/prepared/dyad -I$here -I$here/gui -I$here/tables -I$here/panels -I$here/photo -I$here/pdf -I$here/qr -I$here/gps -I$here/audio_edit -I$android/generated -I$lib/db -I$lib/install -I$lib/install/https -I$lib/crypto/include -I$lib/crypto/include/sodium -I$vendor/libsodium/src/libsodium/include -I$vendor/libsodium/src/libsodium/include/sodium -I$vendor/cjson -I$vendor/miniz -I$vendor/decnumber -I$vendor/sqlite3 -I$vendor/mbedtls/include -I$vendor/curl/include -I$vendor/xlsxio/include -I$vendor/miniaudio -I$vendor/dr_libs -I$vendor/kissfft -I$vendor/geodesic/src -I$vendor/expat/lib -I$vendor/xxhash -I$vendor/md4c/src -I$vendor/jsmn -I$vendor/qrcodegen/c -I$vendor/quirc/lib -I$vendor/stb -I$vendor/libvterm/include -I$vendor/libvterm/src -I$vendor/sdl3/include -I$vendor/llhttp/include -I$vendor/dyad/src -I$out/ssh/include -I$out/tables -I$root/docs/com.mtk.map/http/app"
"$cc" $vf $inc -std=c99 -c "$out/prepared/dyad/dyad.c" -o "$out/obj/74.o"
for source in "$vendor"/libvterm/src/*.c; do
    "$cc" $vf -std=c99 -I"$vendor/libvterm/include" -I"$vendor/libvterm/src" -c "$source" -o "$out/obj/vterm-$(basename "$source" .c).o"
done
"$cc" $vf $inc -std=c99 -DNC_FONT_BUILD -c "$android/font_android.c" -o "$out/font_android.o"
"$cc" $vf $inc -std=c99 -c "$here/gui/port_sdl.c" -o "$out/port_sdl.o"
echo compiling-lmx
"$cc" $vf $inc -std=c99 -Dmain=nc_commander_main -Dreadlink=nc_android_readlink -c "$stage/product/lmx.c" -o "$out/lmx.o"
"$cc" $vf $inc -std=c99 -c "$android/android_entry.c" -o "$out/android_entry.o"
"$cc" -shared -fPIC -o "$out/libmain.so" \
    "$out/android_entry.o" "$out/lmx.o" "$out/port_sdl.o" "$out/font_android.o" \
    "$out/audio_edit.o" "$out/kiss_fft.o" "$out/kiss_fftr.o" "$out/geodesic.o" \
    "$out/port_photo.o" "$out/port_photo_job.o" \
    "$out"/obj/*.o "$out"/ssh/*.o "$out"/tables/*.o -Wl,--whole-archive "$out/https/https.a" -Wl,--no-whole-archive \
    -L"$out" -L"$android/app/src/main/jniLibs/$abi" -lSDL3 -lnc_image -landroid -llog -lm -ldl
jni=$android/app/src/full/jniLibs/$abi
assets=$android/app/src/full/assets
mkdir -p "$jni" "$assets"
cp "$out/libmain.so" "$jni/libmain.so"
cp "$out/libnc_image.so" "$jni/libnc_image.so"
cp "$android/app/src/main/jniLibs/$abi/libSDL3.so" "$jni/libSDL3.so"
cp "$android/app/src/main/jniLibs/$abi/libc++_shared.so" "$jni/libc++_shared.so"
cp "$stage/product/lmx.lmx" "$assets/lmx.lmx"
cp "$here/gui/GLYPHS-LICENSE.txt" "$assets/GLYPHS-LICENSE.txt"
echo "built full $abi"
