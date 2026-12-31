#!/usr/bin/env bash
# Ubuntu x86_64, Android NDK r28c, API 30 (matching the Android app).
set -eo pipefail
export LC_ALL=C
here=$(cd "$(dirname "$0")" && pwd -P)
out=$(realpath -m "${1:?expected a new directory for LMX-Embedded}")
cd "$here/../../.."
bin=${ANDROID_NDK:-${ANDROID_NDK_HOME:?set ANDROID_NDK}}/toolchains/llvm/prebuilt/linux-x86_64/bin
bin=$(cd "$bin" && pwd -P)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
ulimit -s 65536
mkdir "$out" "$work/tool"
tool=$work/tool/lmx
cp seed/linux/lmx.{c,lmx,build} "$work/tool/"
sh tools/lmx_dev/about.sh "$work/tool/lmx_about.h"
source tools/lmx_dev/target_row.sh
lmx_target "$tool.build" ""
gcc $CFLAGS -I"$work/tool" -o "$tool" tools/lmx_dev/tool_main.c $LIBS
"$tool" about | cmp LICENSE -

install -m 755 "$here/cc.sh" "$work/android-cc"
install=$PWD/lmx-dev/libraries/install
export INSTALL_LIST="$install/modules.v2.lmx" INSTALL_PUB="$install/modules.v2.pub"
if [[ $(cat "$INSTALL_PUB") == 7e5b3fe7bde5a95d2900c316c40497a5b1a1be0325268bb8818bd366aa323e81 ]]; then
    echo "Refusing to package the test catalogue key." >&2
    exit 2
fi
for abi in arm64-v8a x86_64; do
    case $abi in
        arm64-v8a) triple=aarch64-linux-android; machine=AArch64 ;;
        x86_64) triple=x86_64-linux-android; machine='Advanced Micro Devices X86-64' ;;
    esac
    echo "Building Android Embedded ($abi)"
    CC="$work/android-cc" HOSTCC=gcc TARGET=linux ANDROID_REAL_CC="$bin/${triple}30-clang" \
        sh "$install/build.sh" "$tool" "$work/$abi" sdk
    sdk=$work/$abi/product
    lib=$out/jniLibs/$abi
    tests=$out/tests/$abi
    mkdir -p "$lib" "$tests"
    cp "$sdk/liblmx.so" "$lib/"
    cp "$sdk/check" "$tests/"
    "$bin/llvm-strip" --strip-unneeded "$lib/liblmx.so" "$tests/check"

    for image in "$lib/liblmx.so" "$tests/check"; do
        readelf -h "$image" | grep -F "Machine:" | grep -F -- "$machine"
        readelf -lW "$image" | awk '
            $1 == "LOAD" { count++; if ($NF != "0x4000" && $NF != "0x10000") exit 1 }
            END { if (!count) exit 1 }'
    done
    readelf -d "$lib/liblmx.so" | grep -F '(SONAME)' | grep -F '[liblmx.so]'
    readelf -l "$tests/check" | grep -F '/system/bin/linker64'
    readelf -d "$tests/check" | grep -F '(NEEDED)' | grep -F '[liblmx.so]'
    nm -D -g --defined-only -P "$lib/liblmx.so" | awk '{print $1}' | sort | cmp "$sdk/exports.txt" -

    # Build both clients against the actual target ABI. Only the standalone
    # C client is distributed. The C++ example also needs the host's libc++.
    "$bin/clang" --driver-mode=g++ --target="${triple}30" -std=c++11 -I"$sdk" \
        "$sdk/bindings/cpp/check.cpp" -L"$lib" -llmx -o "$work/$abi/check-cpp"
    if [[ $abi == arm64-v8a ]]; then
        cp -R "$sdk/bindings" "$sdk/lmx" "$out/"
        cp "$sdk"/{check.c,lmx_loader.h,lmx.h,lmx_module.h,message.c,actors.c,example.c,example.py,table.c,exports.txt} "$out/"
    else
        diff -r "$sdk/bindings" "$out/bindings"
        diff -r "$sdk/lmx" "$out/lmx"
        for file in lmx_loader.h lmx.h lmx_module.h exports.txt; do
            cmp "$sdk/$file" "$out/$file"
        done
    fi
done

python3 -B "$out/bindings/check_abi.py"
sh docs/com.mtk.map/http/network/kit/licenses.sh "$work" linux
mkdir "$out/licenses"
for name in LMX libsodium miniz mbedtls zlib curl CC0-1.0 NOTICES cjson sqlite3; do
    cp "$work/licenses/$name.txt" "$out/licenses/"
done
cp "$here/README.md" "$out/"
