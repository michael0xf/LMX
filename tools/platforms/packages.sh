#!/usr/bin/env bash
# Local builds only. No push, signing or publication.
set -eo pipefail
cd "$(dirname "$0")/../.."
target=${1:?expected linux, linux-sdk, windows-sdk or freedos}
out=$(realpath -m "${2:?specify a new output directory}")
version=${LMX_VERSION:-233-r16}
compact=${COMPACT_VERSION:-233-r4}
embedded=${EMBEDDED_VERSION:-233-abi1-r4}
[[ $version =~ ^[0-9]+-r[0-9]+$ && $compact =~ ^[0-9]+-r[0-9]+$ && $embedded =~ ^[0-9]+-abi1-r[0-9]+$ ]] || exit 2
case $target in linux|linux-sdk|windows-sdk|freedos) ;; *) exit 2 ;; esac
mkdir "$out"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
ulimit -s 65536
export LC_ALL=C
if [[ $target == freedos ]]; then
    x=dev/k3-work/astra-web/x86
    dos=$x/dos
    if [[ -n ${FREEDOS_SDK:-} ]]; then
        source "$FREEDOS_SDK/env.sh"
    else
        bash tools/platforms/freedos.sh "$work/sdk"
        source "$work/sdk/env.sh"
    fi
    unset DOS_DEPS
    sh "$x/core.sh" "$work"
    tool="$work/host/lmx"
    deps="$work/full/deps"
    sh "$dos/full/build.sh" "$tool" "$WATT_TAR_GZ" "$work/full"
    sh "$dos/compact/build.sh" "$tool" "$deps" "$work/compact"
    sh "$dos/downloads/build.sh" "$deps" "$work/compact"
    sh "$dos/compact/check.sh" "$work/compact/terminal/LMX.EXE"
    sh "$dos/compact/test-tags.sh" "$deps" "$work/compact"
    python3 "$dos/downloads/package.py" "$version" "$work/full" "$work/compact" "$out" > "$out/SHA256SUMS"
    (cd "$out" && sha256sum -c SHA256SUMS)
    exit
fi

tool=$work/tool/lmx
mkdir "$work/tool"
cp seed/linux/lmx.{c,lmx,build} "$work/tool/"
sh tools/lmx_dev/about.sh "$work/tool/lmx_about.h"
source tools/lmx_dev/target_row.sh
lmx_target "$tool.build" ""
gcc $CFLAGS -I"$work/tool" -o "$tool" tools/lmx_dev/tool_main.c $LIBS
"$tool" about | cmp LICENSE -
export HOSTCC=gcc CC=gcc RELEASE_TARGET=linux
kit=docs/com.mtk.map/http/network/kit
if [[ $target == linux ]]; then
    export LMX_VERSION="$version" LMX_KIT_WINDOW=1 LMX_DB_CLIENTS=1 LMX_DB_JOBS=3
    export LMX_DB_BUILD="$work/db" SDL_RUNTIME="$work/runtime"
    sh docs/com.mtk.map/lmx_commander/native/gui/prepare-musl.sh "$SDL_RUNTIME"
    sh "$kit/release.sh" "$tool" "$work/full"
    sh "$kit/terminal-linux.sh" "$work/full/LMX-$version-linux-x86_64.zip" "$work/terminal"
    mv "$work"/{full,terminal}/*.zip "$out/"
else
    if [[ $target == windows-sdk ]]; then
        export RELEASE_TARGET=win WINDOWS_CC=x86_64-w64-mingw32-gcc-posix
    fi
    install=$PWD/lmx-dev/libraries/install
    export INSTALL_LIST="$install/modules.lmx" INSTALL_PUB="$install/modules.pub" LMX_TEST_RELEASE=0
    LMX_PRODUCT=loader LMX_VERSION="$compact" sh "$install/compact/release.sh" "$tool" "$work/loader"
    LMX_PRODUCT=embedded LMX_VERSION="$embedded" sh "$install/compact/release.sh" "$tool" "$work/sdk"
    mv "$work"/{loader,sdk}/*.zip "$out/"
    # Include the exact standalone loader, as in the Mac SDK.
    (
        cd "$work"
        unzip -q "$out"/LMX-Compact-*.zip
        mkdir LMX-Embedded
        mv LMX LMX-Embedded/compact
        archive=("$out"/LMX-Embedded-*.zip)
        find LMX-Embedded/compact -type f | sort | zip -q -X -9 "$archive" -@
    )
fi
cd "$out"
for file in *.zip; do unzip -tqq "$file"; done
sha256sum *.zip > SHA256SUMS
sha256sum -c SHA256SUMS
