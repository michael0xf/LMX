#!/usr/bin/env bash
# Prepare the real ABI runtime for each independent C client.
set -euo pipefail
export LC_ALL=C
here=$(cd "$(dirname "$0")" && pwd)
work=$RUNNER_TEMP/clients
out=$RUNNER_TEMP/evidence/$TARGET
mkdir -p "$work" "$out"
command=(python3 -Bu "$here/suite.py" "$TARGET" "$work" "$out")
if [[ ${STAGE:-public} == build ]]; then
    case "$TARGET" in
        android-*|linux-riscv64-musl|windows-x64|linux-arm64) command+=(--build) ;;
    esac
fi
apt_deps() {
    sudo apt-get -o Acquire::Retries=3 update -qq
    sudo apt-get install -y --no-install-recommends "$@"
}
case "$TARGET" in
    linux-x86_64|linux-arm64|mir-linux-x86_64)
        apt_deps libopenmpi-dev libopengl0 libuuid1 libgl1
        ;;
    macos-*)
        bash tools/full/deps.sh
        # The Intel dylib refers to @rpath/libmpi.12.dylib, and the
        # Apple Silicon dylib to Homebrew's open-mpi/lib/libmpi.40.dylib.
        # Keep the Conda version of libiconv out of the system search path.
        if [[ $TARGET == macos-x86_64 ]]; then
            test -f "$RUNNER_TEMP/mpi-tools/lib/libmpi.12.dylib"
        else
            test -f "$(brew --prefix open-mpi)/lib/libmpi.40.dylib"
        fi
        command+=(--cc clang)
        ;;
    windows-*)
        arch=x86_64
        if [[ $TARGET == windows-nt4-x86 ]]; then arch=i686; fi
        apt_deps "gcc-mingw-w64-${arch/_/-}-posix"
        command+=(--cc "$arch-w64-mingw32-gcc-posix" --build-only)
        ;;
    linux-riscv64-musl)
        apt_deps qemu-user
        python3 -m pip install --target "$RUNNER_TEMP/compiler" --no-deps ziglang==0.15.2
        zig=$RUNNER_TEMP/compiler/ziglang/zig
        cd "$work"
        base=https://dl-cdn.alpinelinux.org/alpine/v3.22/main/riscv64
        curl -fsSL --retry 3 "$base/musl-1.2.5-r14.apk" -o musl.apk
        curl -fsSL --retry 3 "$base/vulkan-loader-1.4.313.0-r0.apk" -o vulkan.apk
        echo '90e2f99a641ceabcd5da7acf47c59071f98df4e6e781df772ba3caa758e42276  musl.apk' | sha256sum -c -
        echo 'b17a60950d2b0234d3f8906932ff3745e89d3c629e2ca0a94b433db2adb05435  vulkan.apk' | sha256sum -c -
        tar xzf musl.apk lib/ld-musl-riscv64.so.1
        tar xzf vulkan.apk usr/lib/libvulkan.so.1 usr/lib/libvulkan.so.1.4.313
        cd "$GITHUB_WORKSPACE"
        command+=(--cc "$zig cc -target riscv64-linux-musl -fno-lto" --runner "qemu-riscv64 -s 67108864 -L $work -E LD_LIBRARY_PATH=.:$work/usr/lib")
        ;;
    android-*)
        export JAVA_HOME="$JAVA_HOME_17_X64"
        ndk="$ANDROID_HOME/ndk/28.2.13676358"
        if [[ ! -d $ndk ]]; then
            "$ANDROID_HOME/cmdline-tools/latest/bin/sdkmanager" 'ndk;28.2.13676358'
        fi
        triple=x86_64-linux-android
        if [[ $TARGET == android-arm64 ]]; then triple=aarch64-linux-android; fi
        bin="$ndk/toolchains/llvm/prebuilt/linux-x86_64/bin"
        export ANDROID_NDK="$ndk"
        export ANDROID_ARM64_LIBS="$bin/../sysroot/usr/lib/$triple"
        command+=(--cc "$bin/${triple}30-clang")
        if [[ $TARGET == android-x86_64 ]]; then
            exec bash "$here/../adapters/android.sh" "${command[@]}" --adb
        fi
        apt_deps qemu-user e2fsprogs android-sdk-libsparse-utils
        bash "$here/android-arm64.sh" --prepare
        command+=(--runner "bash $here/android-arm64.sh")
        ;;
    freedos-x86)
        sudo bash tools/platforms/dependencies.sh freedos
        bash tools/platforms/freedos.sh "$RUNNER_TEMP/sdk"
        source "$RUNNER_TEMP/sdk/env.sh"
        id=$(jq -er '.sources[] | select(.targets | index("freedos-x86")) | .run' .github/library-inputs.json)
        gh run download "$id" -n headers-freedos-x86 -D "$RUNNER_TEMP/headers"
        export DOS_HEADERS="$RUNNER_TEMP/includes"
        python3 -B tools/full/dos/clients/headers.py unpack "$RUNNER_TEMP/headers/headers.tar.gz" "$DOS_HEADERS"
        sh tools/full/dos/clients/noise.sh "$DOS_HEADERS/netlib"
        export NOISE_SYS="$DOS_HEADERS/netlib/NOISE386.SYS"
        ;;
    wasm-wasi-node) ;;
    *) exit 2 ;;
esac
"${command[@]}"
