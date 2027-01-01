#!/usr/bin/env bash
# Collect per-archive diagnostics for ports that lack upstream profiles.
# Relocatable outputs are never usable as the Full runtime.
set -euo pipefail
target=${1:?target}
build=${2:?absolute build directory}
mkdir -p "$build"
export LC_ALL=C
flags=()
case $target in
    windows-x64|windows-nt4-x86)
        cpu=x86_64
        if [[ $target == windows-nt4-x86 ]]; then
            cpu=i686
            flags+=(-DLMX_PORT_NT4=ON "-DCMAKE_C_FLAGS=-march=i486 -D_WIN32_WINNT=0x0400 -DWINVER=0x0400")
        fi
        triple=$cpu-w64-mingw32
        export CC=$triple-gcc-posix CXX=$triple-g++-posix NM=$triple-nm AR=$triple-ar LD=$triple-ld
        flags+=(-DCMAKE_SYSTEM_NAME=Windows "-DCMAKE_SYSTEM_PROCESSOR=$cpu"
            "-DCMAKE_FIND_ROOT_PATH=/usr/$triple" -DCMAKE_FIND_ROOT_PATH_MODE_LIBRARY=ONLY
            -DCMAKE_FIND_ROOT_PATH_MODE_INCLUDE=ONLY -DCMAKE_FIND_ROOT_PATH_MODE_PACKAGE=ONLY)
        ;;
    android-arm64|android-x86_64)
        ndk=${ANDROID_NDK:?set ANDROID_NDK}
        abi=x86_64
        [[ $target != android-arm64 ]] || abi=arm64-v8a
        # Commander minSdk and ci-native.sh both target API 30. This exposes
        # Bionic's iconv, getrandom and aligned_alloc without compatibility stubs.
        flags+=("-DCMAKE_TOOLCHAIN_FILE=$ndk/build/cmake/android.toolchain.cmake"
            "-DANDROID_ABI=$abi" -DANDROID_PLATFORM=android-30 -DLMX_ANDROID_API=30
            -DANDROID_STL=c++_shared -DLMX_GRAPHICS_SOKOL_BACKEND=GLES3)
        ndkbin=$ndk/toolchains/llvm/prebuilt/linux-x86_64/bin
        export NM=$ndkbin/llvm-nm AR=$ndkbin/llvm-ar LD=$ndkbin/ld.lld
        ;;
    linux-riscv64-musl)
        : "${ZIG:?zig path}"
        printf '#!/bin/sh\nexec "%s" cc -target riscv64-linux-musl "$@"\n' "$ZIG" > "$build/rv-cc"
        chmod +x "$build/rv-cc"
        export CC=$build/rv-cc NM=llvm-nm AR=llvm-ar LD=ld.lld
        # Sokol needs a real target loader. Use the collection’s own headers
        # and link to the Alpine riscv64 Vulkan ABI. Keep it out of the kit.
        loader=${RV_VULKAN_APK:-"$build/vulkan-loader.apk"}
        if [[ ! -f "$loader" ]]; then
            curl --fail --location --retry 3 https://dl-cdn.alpinelinux.org/alpine/v3.22/main/riscv64/vulkan-loader-1.4.313.0-r0.apk -o "$loader"
        fi
        echo "b17a60950d2b0234d3f8906932ff3745e89d3c629e2ca0a94b433db2adb05435  $loader" | sha256sum -c -
        mkdir -p "$build/vulkan"
        tar xzf "$loader" -C "$build/vulkan" usr/lib/libvulkan.so.1 usr/lib/libvulkan.so.1.4.313
        # Let Ninja track archive dependencies. Zig rejects --dependency-file.
        flags+=(-DCMAKE_SYSTEM_NAME=Linux -DCMAKE_SYSTEM_PROCESSOR=riscv64
            -DCMAKE_LINK_DEPENDS_USE_LINKER=OFF
            -DLMX_WITH_MYSQL=OFF -DLMX_HEADLESS=OFF -DLMX_GRAPHICS_SOKOL_BACKEND=VULKAN
            "-DVulkan_INCLUDE_DIR=$PWD/third_party/lmx_c99_compact/vendor/sdl3/src/video/khronos"
            "-DVulkan_LIBRARY=$build/vulkan/usr/lib/libvulkan.so.1" -DLMX_PLATFORM_SDL_X11=OFF
            -DCMAKE_FIND_ROOT_PATH_MODE_LIBRARY=ONLY -DCMAKE_FIND_ROOT_PATH_MODE_INCLUDE=ONLY
            -DCMAKE_FIND_ROOT_PATH_MODE_PACKAGE=ONLY -DCMAKE_DISABLE_FIND_PACKAGE_PkgConfig=TRUE)
        ;;
    *) exit 2 ;;
esac
# Keep native source profiles separate from the diagnostic build. Report
# configuration blockers even when no target could be compiled.
if cmake -S tools/full -G Ninja -B "$build" -DCMAKE_BUILD_TYPE=MinSizeRel \
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5 -DLMX_PORT_DIAGNOSTIC=ON \
    -DLMX_DB_OPENSSL=OFF "${flags[@]}" > "$build/config.log" 2>&1; then
    ninja -C "$build" -k 0 -j "${JOBS:-4}" full_inventory > "$build/build.log" 2>&1 || tail -5 "$build/build.log"
else
    grep -A5 'CMake Error' "$build/config.log" | head -40 || true
fi
python3 -B tools/full/ports.py "$target" "$build"
case "$target" in
    android-arm64|android-x86_64|linux-riscv64-musl)
        python3 -B tools/full/native/posix-link.py "$build"
        ;;
esac
