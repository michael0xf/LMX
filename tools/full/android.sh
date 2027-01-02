#!/usr/bin/env bash
# Build one native payload for the Android Activity or the terminal.
set -euo pipefail
cd "$(dirname "$0")/../.."
case ${1:?Android ABI} in
    arm64-v8a) arch=arm64 ;;
    x86_64) arch=x86_64 ;;
    *) echo "Unsupported Android ABI: $1" >&2; exit 2 ;;
esac
build=${2:?absolute build directory}
export ANDROID_NDK=${ANDROID_NDK:-${ANDROID_NDK_HOME:?set ANDROID_NDK}}
# Use the NDK toolchain throughout, independent of the bootstrap Tool.
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CC CXX
if ! bash tools/full/ports.sh "android-$arch" "$build" ||
   [[ ! -s "$build/liblmx_full.so" || ! -s "$build/inventory.json" ]]; then
    for log in config android-tls build partial shared; do
        [[ ! -s "$build/$log.log" ]] || tail -25 "$build/$log.log" >&2
    done
    exit 1
fi
# These are the names the Android loader and the Commander client need.
readelf -d "$build/liblmx_full.so" | grep -F '(SONAME)' | grep -F '[liblmx_full.so]'
"$ANDROID_NDK/toolchains/llvm/prebuilt/linux-x86_64/bin/llvm-nm" -D -g --defined-only -P \
    "$build/liblmx_full.so" | awk '{print $1}' > "$build/exports-android.txt"
for symbol in lmx_mysql_open lmx_postgresql_open lmx_mongodb_open lmx_remote_open \
              lmx_mpi_pair ncmpi_create ncmpi_open ncmpi_put_vara_long_all ncmpi_get_vara_long_all; do
    grep -Fx "$symbol" "$build/exports-android.txt"
done
