#!/usr/bin/env bash
# The native ABI belongs to the host. Keep it outside c2m's private musl
# directories and separate from Node's WASI imports.
set -euo pipefail
[[ $# == 2 ]] || { echo 'usage: preview-abi.sh HOST_TOOL DISTRIBUTION' >&2; exit 2; }
tool=$(realpath "$1")
dest=$(realpath "$2")
cd "$(dirname "$0")/../.."
if [[ $(uname -sm) != 'Linux x86_64' ]]; then
    # Local WASI builds remain useful on other hosts.
    exec bash tools/platforms/attach-abi.sh "$dest"
fi
export LC_ALL=C
ulimit -s 65536
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT
# Do not pass MIR's private Linux include tree or database build options to GCC.
unset C_INCLUDE_PATH LMX_DB_CLIENTS LMX_DB_CC LMX_DB_BUILD LMX_DB_CARES LMX_DB_JOBS
CC=gcc HOSTCC=gcc TARGET=linux sh lmx-dev/libraries/install/build.sh "$tool" "$build/sdk" compact-sdk
sdk=$build/sdk/product
strip --strip-unneeded "$sdk/liblmx.so"
bash tools/platforms/attach-abi.sh "$dest" "$sdk"
cp -R lmx-dev/libraries/api/fortran "$dest/abi/"

# MIR already supplies these notices. WASI's font and X11 notices do not
# cover the native host library. Use the same sources as the Compact kit.
for name in LMX libsodium miniz mbedtls zlib curl CC0-1.0 NOTICES; do
    if [[ -s $dest/licenses/$name.txt || -s $dest/abi/licenses/$name.txt ]]; then continue; fi
    if [[ ! -d $build/licenses ]]; then
        LMX_KIT_TARGET=portable sh docs/com.mtk.map/http/network/kit/licenses.sh "$build" linux
        mkdir -p "$dest/licenses"
    fi
    cp "$build/licenses/$name.txt" "$dest/licenses/"
done

# Compile from the distributed headers and run against the final library.
cd "$dest/abi"
readelf -h liblmx.so | grep -F 'Advanced Micro Devices X86-64'
nm -D --defined-only -g -P liblmx.so | awk '{print $1}' | sort | cmp exports.txt -
gcc -std=c99 check.c -L. -llmx -o "$build/check"
LD_LIBRARY_PATH="$PWD" "$build/check"
LD_LIBRARY_PATH="$PWD" "$build/check" about
