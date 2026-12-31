#!/bin/sh
# Local unsigned ZIPs only. The embedded list is supplied already signed.
set -eu
export LC_ALL=C TZ=UTC SOURCE_DATE_EPOCH=946684800 COPYFILE_DISABLE=1
unset ZIP ZIPOPT UNZIP UNZIPOPT ZIPINFO ZIPINFOOPT
umask 022
[ "$#" = 2 ] || { echo 'usage: LMX_VERSION=... LMX_PRODUCT=compact|embedded|tool|loader|all sh compact/release.sh TOOL NEW_DIRECTORY' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../.." && pwd -P)
kit=$root/docs/com.mtk.map/http/network/kit
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
[ -x "$tool" ] && [ -s "$tool.c" ] && [ -s "$tool.lmx" ] && [ -s "$tool.build" ] || exit 2
out=$(cd "$(dirname "$2")" && pwd -P)/$(basename "$2")
[ ! -e "$out" ] && [ ! -L "$out" ] || { echo 'Use a new output folder.' >&2; exit 2; }
product=${LMX_PRODUCT:-compact}
case "$product" in
    compact) products="loader embedded" ;;
    embedded|tool|loader) products=$product ;;
    all) products="loader tool embedded" ;;
    *) echo 'LMX_PRODUCT must be compact, embedded, tool, loader or all.' >&2; exit 2 ;;
esac
version=$LMX_VERSION
case "$version" in ''|[!A-Za-z0-9]*|*[!a-zA-Z0-9._-]*) echo 'Invalid LMX_VERSION' >&2; exit 2 ;; esac
[ "${#version}" -le 64 ] || exit 2
case ${LMX_TEST_RELEASE:-0} in
    0)
        [ "$product" = tool ] || { [ -s "${INSTALL_LIST:-}" ] && [ -s "${INSTALL_PUB:-}" ]; } || {
            echo 'Set INSTALL_LIST and INSTALL_PUB to the signed list and publisher public key. For a local test use LMX_TEST_RELEASE=1.' >&2
            exit 2
        } ;;
    1) ;;
    *) echo 'LMX_TEST_RELEASE must be 0 or 1' >&2; exit 2 ;;
esac
case $(uname -s) in
    Linux) host=linux ;;
    Darwin) host=mac ;;
    MINGW*|MSYS*|CYGWIN*) host=win ;;
    *) exit 2 ;;
esac
TARGET=${RELEASE_TARGET:-$host}
suffix=
case "$host:$TARGET:$(uname -m)" in
    linux:linux:x86_64|linux:linux:aarch64|linux:linux:arm64)
        system=linux-x86_64
        if [ "$(uname -m)" != x86_64 ]; then system=linux-arm64; fi
        compiler=${CC:-gcc}
        sdk_compiler=${SDK_CC:-$compiler} ;;
    mac:mac:arm64|mac:mac:x86_64)
        export MACOSX_DEPLOYMENT_TARGET=11.0
        system=macos-$(uname -m)
        compiler=${CC:-gcc}
        sdk_compiler=$compiler ;;
    mac:mac-x86_64:arm64)
        export MACOSX_DEPLOYMENT_TARGET=11.0
        system=macos-x86_64
        compiler=${X86_64_CC:-${CC:-gcc}}
        sdk_compiler=$compiler
        TARGET=mac ;;
    linux:win:x86_64|win:win:x86_64)
        system=windows-x64
        suffix=.exe
        if [ "$host" = win ]; then compiler=${CC:-gcc}; else compiler=${WINDOWS_CC:-x86_64-w64-mingw32-gcc}; fi
        sdk_compiler=$compiler ;;
    *) echo 'Unsupported target. Build on Linux, macOS or Win64 with a native compiler or target Win64 from x86-64 Linux.' >&2; exit 2 ;;
esac
. "$kit/release-gcc.sh"
native_target=$TARGET
if [ "$TARGET" = linux ]; then native_target=host; fi
loader_compiler=$compiler
loader_target=$native_target
if [ "$system" = linux-x86_64 ] && { [ "$product" = loader ] || [ "$product" = compact ] || [ "$product" = all ]; }; then
    loader_compiler=${MUSL_CC:-musl-gcc}
    loader_target=static
fi
if [ "$product" = loader ] || [ "$product" = compact ] || [ "$product" = all ]; then require_release_gcc "$loader_compiler" || exit 2; fi
if [ "$product" = tool ] || [ "$product" = all ]; then require_release_gcc "$compiler" || exit 2; fi
if [ "$product" = embedded ] || [ "$product" = compact ] || [ "$product" = all ]; then require_release_gcc "$sdk_compiler" || exit 2; fi
if [ "$system" = macos-x86_64 ]; then
    case "$("$compiler" -dumpmachine)" in
        x86_64-apple-darwin*) ;;
        *) echo "Expected x86_64-apple-darwin GCC: $compiler" >&2; exit 2 ;;
    esac
fi
for cmd in zip unzip; do
    command -v "$cmd" >/dev/null || { echo "Missing $cmd" >&2; exit 2; }
done
. "$kit/digest.sh"
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
trap 'exit 1' INT TERM HUP
mkdir "$stage/zips" "$stage/home"
if [ "$product" != tool ]; then
    # Freeze the pair before compiling either product.
    cp "${INSTALL_LIST:-$here/../modules.v2.lmx}" "$stage/modules.lmx"
    cp "${INSTALL_PUB:-$here/../modules.v2.pub}" "$stage/modules.pub"
    export INSTALL_LIST="$stage/modules.lmx" INSTALL_PUB="$stage/modules.pub"
    # Identify the test public key even if modules.pub now contains the
    # publisher's key. Never inspect a private key or sign an artifact.
    if [ "${LMX_TEST_RELEASE:-0}" = 0 ] && [ "$(cat "$INSTALL_PUB")" = "7e5b3fe7bde5a95d2900c316c40497a5b1a1be0325268bb8818bd366aa323e81" ]; then
        echo 'The fixture key is for LMX_TEST_RELEASE=1 only.' >&2
        exit 2
    fi
fi
cd "$root"
export TARGET LMX_KIT_TARGET=$native_target CC="$kit/release-cc.sh"
select_cc() {
    unset LMX_KIT_NO_ATOMIC
    export LMX_KIT_CC="$1"
    set --
    if [ "$LMX_KIT_TARGET" = static ]; then set -- -static; fi
    if [ "$TARGET" = linux ] && "$LMX_KIT_CC" "$@" -std=c99 "$kit/portability/atomics.c" -o "$stage/link" 2>"$stage/link.log"; then
        export LMX_KIT_NO_ATOMIC=1
    fi
}
notices() {
    mkdir "$1/licenses"
    if [ -s "$stage/source/licenses/ca-roots.txt" ]; then
        cp "$stage/source/licenses/ca-roots.txt" "$1/licenses/"
    fi
    if [ "$TARGET" = win ]; then cp "$stage/source/licenses/winpthreads.txt" "$1/licenses/"; fi
    for notice in LMX libsodium miniz mbedtls zlib curl CC0-1.0 NOTICES; do
        cp "$stage/source/licenses/$notice.txt" "$1/licenses/"
    done
    if [ "${LMX_TEST_RELEASE:-0}" = 1 ]; then
        echo 'Test catalogue and public key. Do not publish this archive.' >"$1/TEST-ONLY.txt"
    fi
}
archive() {
    pkg=$1
    shift
    if [ "$TARGET" = linux ]; then
        strip --strip-unneeded "$@"
        if [ "$LMX_KIT_TARGET" = static ]; then
            readelf -W -l -d -V "$@" >"$stage/elf"
            if grep -Eq 'INTERP|NEEDED|GLIBC_' "$stage/elf"; then
                echo 'Expected a static musl executable.' >&2
                exit 2
            fi
        else
            sh "$kit/glibc.sh" "$@"
        fi
    fi
    find "$pkg" -type d -exec chmod 755 {} +
    find "$pkg" -type f -exec chmod 644 {} +
    chmod 755 "$@"
    label=$(basename "$pkg")
    if [ "$label" = LMX ]; then
        # Only publish the combined kit for a Compact build.
        if [ "$product" = compact ]; then return 0; fi
        label=LMX-Loader
    elif [ "$label" = LMX-Embedded ] && [ "$product" = compact ]; then
        chmod 755 "$pkg/compact/lmx$suffix"
    fi
    name="$label-$version-$system.zip"
    (
        cd "$stage"
        label=$(basename "$pkg")
        find "$label" -exec touch -t 200001010000.00 {} +
        find "$label" -type f -print >paths
        sort paths >ordered
        zip -q -X -9 "zips/$name" -@ <ordered
        zip -Tq "zips/$name"
        cd zips
        sum=$(digest "$name")
        [ "${#sum}" = 64 ] || exit 2
        printf '%s  %s\n' "$sum" "$name" >>SHA256SUMS
    )
}
mkdir "$stage/source"
LMX_KIT_TARGET="$loader_target" sh "$kit/licenses.sh" "$stage/source" "$TARGET"

for item in $products; do
    case $item in
        loader)
            loader=$stage/LMX
            mkdir "$loader"
            export LMX_KIT_TARGET=$loader_target
            select_cc "$loader_compiler"
            sh "$here/../build.sh" "$tool" "$stage/loader" loader
            cp "$stage/loader/product/lmx$suffix" "$loader/"
            if [ "$system" = macos-x86_64 ]; then
                file -b "$loader/lmx$suffix" | grep -Fq x86_64 || {
                    echo "Expected x86_64 Mach-O: $loader/lmx$suffix" >&2
                    exit 2
                }
            fi
            notices "$loader"
            if [ "$loader_target" = static ]; then cp "$stage/source/licenses/musl.txt" "$loader/licenses/"; fi
            cp "$root/third_party/sljit/LICENSE" "$loader/licenses/sljit.txt"
            cp "$here/LOADER.md" "$loader/README.md"
            archive "$loader" "$loader/lmx$suffix"
            export LMX_KIT_TARGET=$native_target
            exe=$loader/lmx$suffix
            check=$exe ;;
        tool)
            sdktool=$stage/LMX-Tool
            mkdir "$sdktool"
            select_cc "$compiler"
            sh "$here/tool.sh" "$tool" "$sdktool" "$stage/tool"
            mkdir "$sdktool/licenses"
            cp LICENSE "$sdktool/licenses/LMX.txt"
            cp "$stage/source/licenses/cjson.txt" "$sdktool/licenses/"
            cp "$here/TOOL.md" "$sdktool/README.md"
            archive "$sdktool" "$sdktool/lmx$suffix" "$sdktool/check$suffix"
            exe=$sdktool/lmx$suffix
            check=$sdktool/check$suffix ;;
        embedded)
            sdk=$stage/LMX-Embedded
            mkdir "$sdk"
            select_cc "$sdk_compiler"
            sh "$here/../build.sh" "$tool" "$stage/sdk" sdk
            case $TARGET in
                linux) dll=liblmx.so ;;
                mac) dll=liblmx.dylib ;;
                win) dll=lmx.dll; cp "$stage/sdk/product/lmx.def" "$stage/sdk/product/liblmx.dll.a" "$sdk/" ;;
            esac
            for file in "$dll" "check$suffix" check.c lmx_loader.h lmx.h lmx_module.h message.c actors.c example.c example.py table.c exports.txt; do
                cp "$stage/sdk/product/$file" "$sdk/"
            done
            cp -R "$stage/sdk/product/bindings" "$sdk/"
            mkdir "$sdk/pascal" "$sdk/fortran"
            cp "$here/../../api/pascal/"*.pas "$here/../../api/pascal/README.md" "$here/../../api/pascal/nt4rtl.py" "$sdk/pascal/"
            cp "$here/../../api/fortran/"*.f90 "$here/../../api/fortran/generate.py" "$here/../../api/fortran/README.md" "$sdk/fortran/"
            mkdir "$sdk/lmx"
            cp "$stage/sdk/product/lmx/"*.py "$sdk/lmx/"
            notices "$sdk"
            cp "$stage/source/licenses/cjson.txt" "$stage/source/licenses/sqlite3.txt" "$sdk/licenses/"
            cp "$here/SDK.md" "$sdk/README.md"
            if [ "$product" = compact ]; then
                cp -R "$stage/LMX" "$sdk/compact"
            fi
            archive "$sdk" "$sdk/$dll" "$sdk/check$suffix"
            exe=$sdk/check$suffix
            check=$exe ;;
    esac
    if [ "$host" = "$TARGET" ]; then
        (
            cd "$stage/home"
            export HOME="$stage/home" PATH=''
            "$exe" about > "$stage/notice"
            if [ "$item" = loader ]; then "$check" check; else "$check"; fi
        )
        if [ "$TARGET" = win ]; then
            tr -d '\r' < "$stage/notice" > "$stage/text"
            tr -d '\r' < LICENSE > "$stage/license"
            cmp "$stage/license" "$stage/text"
        else
            cmp LICENSE "$stage/notice"
        fi
    else
        echo "Cross-built $item for $system. Run its check on the target."
    fi
done
mkdir "$out"
mv "$stage/zips/"* "$out/"
cat "$out/SHA256SUMS"
