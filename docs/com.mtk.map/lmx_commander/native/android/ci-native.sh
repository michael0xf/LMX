#!/usr/bin/env bash
# Run from the checkout root, with one clean runner per ABI.
set -eo pipefail
abi=$1
case $abi in
  arm64-v8a) triple=aarch64-linux-android ;;
  x86_64) triple=x86_64-linux-android ;;
  *) exit 2 ;;
esac
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export ANDROID_API=30
export TOOL="$work/tool/lmx"
mkdir -p "$work/tool"
cp seed/linux/lmx.{c,lmx,build} "$work/tool/"
. tools/lmx_dev/target_row.sh
lmx_target "$TOOL.build" ""
gcc $CFLAGS -o "$TOOL" "$TOOL.c" $LIBS
export FULL_STAGE="$work/full/stage" COMPACT_STAGE="$work/compact/stage" LOADER_STAGE="$work/loader"
NC_SDL=1 LMX_START=full LMX_DB_CLIENTS=0 sh "$here/translate.sh" "$work/full"
NC_SDL=1 LMX_START=compact LMX_DB_CLIENTS=0 sh "$here/translate.sh" "$work/compact"
sh "$here/translate-loader.sh" "$LOADER_STAGE"

# Build the same SDL revision as the bundled Java activity, without an old APK.
cmake -S third_party/lmx_c99_compact/vendor/sdl3 -B "$work/sdl" -G Ninja \
  -DCMAKE_TOOLCHAIN_FILE="$ANDROID_NDK/build/cmake/android.toolchain.cmake" \
  -DANDROID_ABI="$abi" -DANDROID_PLATFORM=android-30 -DANDROID_STL=c++_shared \
  -DCMAKE_BUILD_TYPE=Release -DSDL_SHARED=ON -DSDL_STATIC=OFF -DSDL_ANDROID_JAR=OFF \
  -DSDL_TEST_LIBRARY=OFF -DSDL_TESTS=OFF -DSDL_EXAMPLES=OFF -DSDL_INSTALL=OFF
cmake --build "$work/sdl" --target SDL3-shared --parallel 3
libs="$here/app/src/main/jniLibs/$abi"
mkdir -p "$libs"
cp "$work/sdl/libSDL3.so" "$libs/"
cp "$ANDROID_NDK/toolchains/llvm/prebuilt/linux-x86_64/sysroot/usr/lib/$triple/libc++_shared.so" "$libs/"
sh "$here/build-native.sh" full "$abi" "$work/native"
sh "$here/build-native.sh" compact "$abi" "$work/native"
sh "$here/build-native.sh" loader "$abi" "$work/native"
cd "$here/app/src"
mkdir -p "$RUNNER_TEMP/native"
cp --parents full/jniLibs/"$abi"/*.so compact/jniLibs/"$abi"/*.so loader/jniLibs/"$abi"/libmain.so "$RUNNER_TEMP/native/"
if [ "$abi" = arm64-v8a ]; then
  cp --parents {full,compact}/assets/{lmx.lmx,GLYPHS-LICENSE.txt} "$RUNNER_TEMP/native/"
fi
