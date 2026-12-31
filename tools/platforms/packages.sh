#!/usr/bin/env bash
# Local builds only. No push, signing or publication.
set -eo pipefail
cd "$(dirname "$0")/../.."
target=${1:?expected linux, windows, mac, linux-sdk, windows-sdk, mac-sdk, nt4 or freedos}
out=${2:?specify a new output directory}
[[ $out == /* ]] || out=$PWD/$out
case $target in nt4|freedos) default_version=233-r18 ;; *) default_version=233-r17 ;; esac
version=${LMX_VERSION:-$default_version}
compact=${COMPACT_VERSION:-233-r5}
embedded=${EMBEDDED_VERSION:-233-abi1-r5}
[[ $version =~ ^[0-9]+-r[0-9]+$ && $compact =~ ^[0-9]+-r[0-9]+$ && $embedded =~ ^[0-9]+-abi1-r[0-9]+$ ]] || exit 2
case $target in linux|windows|mac|linux-sdk|windows-sdk|mac-sdk|nt4|freedos) ;; *) exit 2 ;; esac
if [[ $target == mac* ]]; then
    [[ $(uname) == Darwin && ( $(uname -m) == x86_64 || $(uname -m) == arm64 ) ]] || { echo "Use macOS arm64 or Intel"; exit 2; }
else
    [[ $(uname -sm) == 'Linux x86_64' ]] || exit 2
fi
mkdir "$out"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [[ $(uname) == Linux ]]; then ulimit -s 65536; fi
export LC_ALL=C
if [[ $target != freedos ]]; then
    sh lmx-dev/libraries/install/https/release-ca.sh "$work/ca"
    export INSTALL_CA_FILE="$work/ca/mozilla.pem" INSTALL_CA_NOTICE="$work/ca/ca-roots.txt"
fi
if [[ $target == nt4 ]]; then
    x=dev/k3-work/astra-web/x86
    sh "$x/core.sh" "$work"
    bash "$x/nt/full/build.sh" "$work/host/lmx" "$work/full"
    bash "$x/nt/compact/build.sh" "$work/host/lmx" "$work/full" "$work/compact"
    python3 "$x/nt/downloads.py" "$version" "$work/full" "$work/compact" "$out" > "$out/SHA256SUMS"
    python3 -B tools/platforms/check-desktop.py "$out"/*.zip
    (cd "$out" && sha256sum -c SHA256SUMS)
    exit
fi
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
    DOS_STANDALONE=1 sh "$dos/compact/check.sh" "$work/compact/terminal/LMX.EXE"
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
if [[ $target == mac* ]]; then
    source tools/platforms/mac-tool.sh
else
    gcc $CFLAGS -I"$work/tool" -o "$tool" tools/lmx_dev/tool_main.c $LIBS
    "$tool" about | cmp LICENSE -
    export HOSTCC=gcc CC=gcc RELEASE_TARGET=linux
fi
kit=docs/com.mtk.map/http/network/kit
if [[ $target != *-sdk ]]; then
    export LMX_VERSION="$version" LMX_KIT_WINDOW=1 LMX_DB_CLIENTS=1 LMX_DB_JOBS=3
    export LMX_DB_BUILD="$work/db" SDL_RUNTIME="$work/runtime"
    case $target in
        linux)
            # musl-tools excludes glibc's include root. Expose only the
            # kernel UAPI needed by the bundled OpenSSL and database clients.
            uapi="$work/uapi"
            mkdir "$uapi"
            ln -s /usr/include/linux "$uapi/linux"
            ln -s /usr/include/asm-generic "$uapi/asm-generic"
            ln -s "/usr/include/$(gcc -print-multiarch)/asm" "$uapi/asm"
            export C_INCLUDE_PATH="$uapi${C_INCLUDE_PATH:+:$C_INCLUDE_PATH}"
            printf '%s\n' '#include <sys/mman.h>' '#include <linux/mman.h>' |
                "${MUSL_CC:-musl-gcc}" -E -x c - >/dev/null
            NC_FONT_TTF=/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf MUSL_LOADER=bundled \
                sh docs/com.mtk.map/lmx_commander/native/gui/prepare-musl.sh "$SDL_RUNTIME"
            cp /usr/share/doc/fonts-dejavu-core/copyright "$SDL_RUNTIME/licenses/DejaVuSansMono.txt" ;;
        windows) source tools/platforms/windows-runtime.sh ;;
        mac) export CC="$HOSTCC"; unset SDL_RUNTIME ;;
    esac
    sh "$kit/release.sh" "$tool" "$work/full"
    if [[ $target == linux ]]; then
        sh "$kit/terminal-linux.sh" "$work/full/LMX-$version-linux-x86_64.zip" "$work/terminal"
        mv "$work"/terminal/*.zip "$out/"
    fi
    mv "$work"/full/*.zip "$out/"
else
    if [[ $target == windows-sdk ]]; then
        export RELEASE_TARGET=win WINDOWS_CC=x86_64-w64-mingw32-gcc-posix
    fi
    install=$PWD/lmx-dev/libraries/install
    export INSTALL_LIST="$install/modules.v2.lmx" INSTALL_PUB="$install/modules.v2.pub" LMX_TEST_RELEASE=0
    LMX_PRODUCT=loader LMX_VERSION="$compact" sh "$install/compact/release.sh" "$tool" "$work/loader"
    LMX_PRODUCT=embedded LMX_VERSION="$embedded" sh "$install/compact/release.sh" "$tool" "$work/sdk"
    mv "$work"/sdk/*.zip "$out/"
    # Include the exact standalone loader, as in the Mac SDK.
    (
        cd "$work"
        unzip -q loader/LMX-Compact-*.zip
        mkdir LMX-Embedded
        mv LMX LMX-Embedded/compact
        archive=("$out"/LMX-Embedded-*.zip)
        find LMX-Embedded/compact -type f | sort | zip -q -X -9 "$archive" -@
    )
fi
python3 -B tools/platforms/check-desktop.py "$out"/*.zip
cd "$out"
for file in *.zip; do unzip -tqq "$file"; done
if [[ $(uname) == Darwin ]]; then
    shasum -a 256 *.zip > SHA256SUMS
    shasum -a 256 -c SHA256SUMS
else
    sha256sum *.zip > SHA256SUMS
    sha256sum -c SHA256SUMS
fi
