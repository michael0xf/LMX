#!/usr/bin/env bash
# Run from the checkout root, with one clean runner per ABI.
set -eo pipefail
abi=$1
case $abi in
  arm64-v8a) triple=aarch64-linux-android; arch=arm64 ;;
  x86_64) triple=x86_64-linux-android; arch=x86_64 ;;
  *) exit 2 ;;
esac
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export ANDROID_API=30
# Android does not expose the desktop PEM locations used by libcurl.
# Both flavours use the same verified public roots as the desktop loader.
sh lmx-dev/libraries/install/https/release-ca.sh "$work/ca"
export INSTALL_CA_FILE="$work/ca/mozilla.pem" INSTALL_CA_NOTICE="$work/ca/ca-roots.txt"
# Stage the shared sources once, before this checkout acquires generated
# files. The two runners supply distinct native Tools to the merged APK.
assets=$RUNNER_TEMP/native/full/assets
mkdir -p "$assets/LMX-Tool"
if [ "$abi" = arm64-v8a ]; then
  python3 tools/platforms/source-kit.py "$assets/core" --full
  python3 tools/platforms/source-kit.py "$RUNNER_TEMP/native/compact/assets/core"
fi
bash tools/platforms/kit-tool.sh "android-$arch" "$assets/LMX-Tool/$abi"
export TOOL="$work/tool/lmx"
mkdir -p "$work/tool"
cp seed/linux/lmx.{c,lmx,build} "$work/tool/"
. tools/lmx_dev/target_row.sh
lmx_target "$TOOL.build" ""
gcc $CFLAGS -o "$TOOL" "$TOOL.c" $LIBS
export FULL_STAGE="$work/full/stage"
NC_SDL=1 LMX_START=full sh "$here/translate.sh" "$work/full"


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
bash tools/embedded/android/pack-compact.sh "$abi" "$work/native/compact-$abi" "$RUNNER_TEMP/cli"
cd "$here/app/src"
mkdir -p "$RUNNER_TEMP/native"
cp --parents full/assets/full/"$abi"/inventory.json "$RUNNER_TEMP/native/"
cp --parents full/jniLibs/"$abi"/*.so compact/jniLibs/"$abi"/*.so "$RUNNER_TEMP/native/"
cp "compact/jniLibs/$abi/liblmx.so" "$RUNNER_TEMP/native/full/jniLibs/$abi/"
if [ "$abi" = arm64-v8a ]; then
  # A nested source archive preserves .gitignore and language-specific filenames.
  (cd "$RUNNER_TEMP/cli/LMX"; find bindings python licenses -type f | LC_ALL=C sort | zip -q -X -9 "$RUNNER_TEMP/adapters.zip" -@
   zip -q -X -9 "$RUNNER_TEMP/adapters.zip" *.h *.c *.py ABI.md exports.txt)
  for flavor in full compact; do
    mkdir -p "$RUNNER_TEMP/native/$flavor/assets"
    cp "$RUNNER_TEMP/adapters.zip" "$RUNNER_TEMP/native/$flavor/assets/"
  done
  cp --parents full/assets/{lmx.lmx,GLYPHS-LICENSE.txt} compact/assets/{lmx*.h,exports.txt} "$RUNNER_TEMP/native/"
fi
