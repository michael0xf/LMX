#!/bin/sh
# Native GCC release on Linux or macOS. Linux can also cross-build Windows x64.
# The output directory is published locally only once every step succeeds.
set -eu
export LC_ALL=C
. "$(dirname "$0")/../../../lmx_commander/native/build_options.sh"
usage() { echo 'usage: LMX_VERSION=VERSION sh kit/release.sh [--no-graphics] [--no-audio] TOOL NEW_DIRECTORY' >&2; exit 2; }
[ "$#" = 2 ] || usage
version=${LMX_VERSION:-}
case "$version" in
    '') echo 'Set LMX_VERSION explicitly before building a release.' >&2; exit 2 ;;
    [!A-Za-z0-9]*|*[!A-Za-z0-9._-]*) echo 'Invalid LMX_VERSION.' >&2; exit 2 ;;
esac
[ "${#version}" -le 64 ] || usage
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../../.." && pwd -P)
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
[ -x "$tool" ] && [ -r "$tool.c" ] && [ -r "$tool.build" ] && [ -r "$tool.lmx" ] || {
    echo 'Expected the built Tool with its .c, .build and .lmx files.' >&2; exit 2; }
[ ! -e "$2" ] && [ ! -L "$2" ] || { echo 'Use a new output directory.' >&2; exit 2; }
parent=$(cd "$(dirname "$2")" && pwd -P)
out=$parent/$(basename "$2")
export TZ=UTC SOURCE_DATE_EPOCH=946684800
unset ZIP ZIPOPT UNZIP UNZIPOPT ZIPINFO ZIPINFOOPT
export COPYFILE_DISABLE=1
umask 022
cd "$root"
. "$here/release-gcc.sh"
hostcc=${HOSTCC:-${CC:-gcc}}
case "$(uname -s):$(uname -m)" in
    Linux:aarch64)
        targets=${RELEASE_TARGET:-arm64-gnu}
        ARM64_CC=${ARM64_CC:-musl-gcc}
        case $targets in arm64-gnu|arm64) ;; *) usage ;; esac ;;
    Linux:x86_64)
        targets=${RELEASE_TARGET:-linux}
        export MUSL_CC=${MUSL_CC:-musl-gcc}
        ARM64_CC=${ARM64_CC:-aarch64-linux-musl-gcc}
        WINDOWS_CC=${WINDOWS_CC:-x86_64-w64-mingw32-gcc}
        case $targets in linux|win|arm64) ;; *) usage ;; esac
        if [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
            export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
        fi ;;
    Darwin:arm64|Darwin:x86_64)
        export MACOSX_DEPLOYMENT_TARGET=11.0
        targets=${RELEASE_TARGET:-mac}
        case $targets in
            mac) ;;
            mac-x86_64)
                hostcc=${X86_64_CC:-$hostcc} ;;
            *) usage ;;
        esac ;;
    *) echo 'Build on x86-64 or ARM64 Linux or macOS.' >&2; exit 2 ;;
esac
require_release_gcc "$hostcc" || exit 2
if [ "$targets" = mac-x86_64 ]; then
    case "$("$hostcc" -dumpmachine)" in
        x86_64-apple-darwin*) ;;
        *) echo "Expected x86_64-apple-darwin GCC: $hostcc" >&2; exit 2 ;;
    esac
    export CMAKE_OSX_ARCHITECTURES=x86_64
fi
require_windows_gcc() {
    require_release_gcc "$1" || return 2
    [ "$("$1" -dumpmachine)" = x86_64-w64-mingw32 ] || {
        echo "Expected MinGW-w64 x64 GCC: $1" >&2; return 2; }
}
export LMX_DB_CLIENTS=${LMX_DB_CLIENTS:-1}
case "$LMX_DB_CLIENTS" in
    1)
        case "$targets" in
            win)
                export LMX_DB_CC=${LMX_DB_CC:-$WINDOWS_CC}
                require_windows_gcc "$LMX_DB_CC" || exit 2 ;;
            linux)
                export LMX_DB_CC=${LMX_DB_CC:-$MUSL_CC}
                require_release_gcc "$LMX_DB_CC" || exit 2 ;;
            arm64)
                echo "Server clients are unavailable for $targets. Choose LMX_DB_CLIENTS=0 explicitly for a SQLite-only $targets kit." >&2
                exit 2 ;;
            *)
                export LMX_DB_CC=${LMX_DB_CC:-$hostcc}
                require_release_gcc "$LMX_DB_CC" || exit 2 ;;
        esac ;;
    0) ;;
    *) echo 'LMX_DB_CLIENTS must be 0 or 1' >&2; exit 2 ;;
esac
case "$targets" in
    linux|win)
        if [ "$targets" = win ]; then
            require_windows_gcc "$WINDOWS_CC" || exit 2
        else
            require_release_gcc "$MUSL_CC" || exit 2
            "$MUSL_CC" -std=c99 -E -x c - >/dev/null <<'CHECK_MUSL'
#include <features.h>
#if !defined(__linux__) || !defined(__x86_64__) || defined(__GLIBC__)
#error Linux x86-64 requires musl-gcc for the complete kit
#endif
CHECK_MUSL
        fi
        LMX_KIT_WINDOW=${LMX_KIT_WINDOW:-1} ;;
esac
case ${LMX_KIT_WINDOW:-0} in
    0) ;;
    1)
        if [ "${LMX_NO_GRAPHICS:-0}" = 1 ]; then
            LMX_KIT_WINDOW=0
        else
            case $targets in
                linux)
                    [ -n "${SDL_RUNTIME:-}" ] && [ -x "$SDL_RUNTIME/ld-musl-x86_64.so.1" ] || {
                        echo 'Set SDL_RUNTIME to the musl desktop runtime with ld-musl-x86_64.so.1.' >&2
                        exit 2
                    } ;;
                arm64-gnu)
                    export SDL_CC=${SDL_CC:-$hostcc} FONT_CC=${FONT_CC:-$hostcc} PLATFORM_CC=${PLATFORM_CC:-$hostcc}
                    for compiler in "$SDL_CC" "$FONT_CC" "$PLATFORM_CC"; do
                        require_release_gcc "$compiler" || exit 2
                    done ;;
                mac|mac-x86_64)
                    # SDL Metal needs Apple clang (-fobjc-arc). GNU GCC has no ARC.
                    export SDL_CC=${SDL_CC:-cc} FONT_CC=${FONT_CC:-clang} PLATFORM_CC=${PLATFORM_CC:-cc} ;;
                win) [ -n "${SDL_RUNTIME:-}" ] || { echo 'Set SDL_RUNTIME to the Windows runtime.' >&2; exit 2; } ;;
                *) echo 'Select one desktop RELEASE_TARGET for LMX_KIT_WINDOW=1.' >&2; exit 2 ;;
            esac
        fi ;;
    *) echo 'LMX_KIT_WINDOW must be 0 or 1.' >&2; exit 2 ;;
esac
case "$targets" in
    linux|arm64-gnu|arm64) command -v readelf >/dev/null || { echo 'Install readelf (binutils).' >&2; exit 2; } ;;
    win) command -v objdump >/dev/null || { echo 'Install objdump (binutils).' >&2; exit 2; } ;;
esac
for required in zip unzip; do
    command -v "$required" >/dev/null || { echo "Missing build command: $required" >&2; exit 2; }
done
case "$targets" in
    arm64) require_release_gcc "$ARM64_CC" || exit 2 ;;
esac
. "$here/digest.sh"
# Published kits always carry the interpreter, including when the caller
# normally builds the compact development version.
export LMX_KIT_VERSION="$version" LMX_START=full HOSTCC="$hostcc"
stage=$(mktemp -d "$parent/.commander.XXXXXXXX")
trap 'rm -rf "$stage"' EXIT
trap 'exit 1' HUP INT TERM
mkdir "$stage/out"
if [ "$targets" = win ] && [ "$LMX_DB_CLIENTS" = 1 ]; then
    # Keep cross-built SDKs separate from the native database cache.
    export LMX_DB_BUILD=${LMX_DB_BUILD:-"$stage/db-win"}
elif [ "$targets" = linux ] && [ "$LMX_DB_CLIENTS" = 1 ]; then
    export LMX_DB_BUILD=${LMX_DB_BUILD:-"$stage/db-musl"}
fi
check_windows_clients() {
    for label in 'MySQL (Trilogy)' 'PostgreSQL (libpq)' 'MongoDB C Driver' 'libbson (including jsonsl)' 'OpenSSL 3'; do
        grep -Fxq "$label" "$1/licenses/DB-NOTICES.txt" || {
            echo "Missing Windows database license notice: $label" >&2; return 1; }
    done
    set -- "$1/terminal/lmx.exe" "$1/window/lmx.exe"
    if [ "${LMX_KIT_WINDOW:-0}" != 1 ]; then set -- "$1"; fi
    for app do
        for marker in 'Trilogy ' 'libpq %d.%d' 'libmongoc' 'MySQL %s, PostgreSQL %s, MongoDB %s'; do
            grep -aFq "$marker" "$app" || {
                echo "Missing Windows database marker in $app: $marker" >&2; return 1; }
        done
    done
    printf '%s\n' 'Static Windows database checks passed. Run terminal\lmx.exe dbClients separately on Windows.' >&2
}
sh "$here/portability/build.sh" "$tool" "$stage/guard"
for target in $targets; do
    platform=$target
    policy=$target
    case "$target" in
        arm64-gnu) system=linux-arm64-gnu; cc=$hostcc; suffix=; platform=linux ;;
        arm64) system=linux-arm64; cc=$ARM64_CC; suffix=; platform=linux; policy=static ;;
        linux) system=linux-x86_64; cc=$MUSL_CC; suffix= ;;
        win) system=windows-x64; cc=$WINDOWS_CC; suffix=.exe ;;
        mac) system=macos-$(uname -m); cc=$hostcc; suffix= ;;
        mac-x86_64) system=macos-x86_64; cc=$hostcc; suffix=; platform=mac; policy=mac ;;
    esac
    unset LMX_KIT_NO_ATOMIC
    if [ "$platform" = linux ]; then
        set --
        if [ "$policy" = static ] || [ "$target" = linux ]; then set -- -static; fi
        probe=atomics
        if [ "$target" = arm64 ]; then probe=arm64; fi
        if [ "$target" = arm64-gnu ]; then
            "$cc" -std=c99 -E -x c - >/dev/null <<'CHECK_ARM64'
#include <features.h>
#if !defined(__linux__) || !defined(__aarch64__) || !defined(__AARCH64EL__) || !defined(__GLIBC__)
#error This release requires a native little-endian Linux ARM64 glibc compiler
#endif
CHECK_ARM64
        fi
        if "$cc" "$@" -std=c99 "$here/portability/$probe.c" -o "$stage/link" 2>"$stage/link.log"; then
            export LMX_KIT_NO_ATOMIC=1
        elif [ "$policy" = static ] || [ "$target" = linux ]; then
            cat "$stage/link.log" >&2
            echo "The static compiler must provide the atomic operations." >&2
            exit 2
        else
            echo "Using libatomic for $cc" >&2
        fi
    fi
    name="LMX-$LMX_KIT_VERSION-$system.zip"
    echo "Building $name"
    mkdir "$stage/$target"
    dir=$stage/$target/LMX
    set -- "$tool" "$dir"
    if [ "${LMX_KIT_WINDOW:-0}" = 1 ]; then
        if [ "$target" = win ] || [ "$target" = linux ]; then
            set -- "$@" "$SDL_RUNTIME"
        else
            window_cc=$hostcc
            if [ "$platform" = mac ]; then window_cc=${SDL_CC:-cc}; fi
            TOOL="$tool" CC="$window_cc" sh "$here/window.sh" --runtime "$stage/runtime"
            set -- "$@" "$stage/runtime"
        fi
    fi
    LMX_KIT_CC="$cc" LMX_KIT_TARGET="$policy" TARGET="$platform" CC="$here/release-cc.sh" \
        sh "$here/build.sh" -- "$@"
    sh "$here/portability/inspect.sh" "$stage/guard/driver/product/lmx" "$policy" "$dir"
    if [ "$LMX_DB_CLIENTS" = 1 ]; then
        if [ "$target" = win ]; then check_windows_clients "$dir"
        else sh "$here/check-db.sh" "$dir"
        fi
    fi
    if [ "$target" != win ] && [ "$target" != arm64 ]; then sh "$here/check-scripts.sh" "$dir"; fi
    (
        cd "$stage/$target"
        find LMX -type d -exec chmod 755 {} +
        find LMX -type f -exec chmod 644 {} +
        set -- "$dir/lmx$suffix" "$dir/terminal/lmx$suffix" "$dir/tree/lmx$suffix" \
            "$dir/client/lmx$suffix" "$dir/pair/lmx-pair$suffix" "$dir/check/lmx$suffix"
        if [ "$target" = arm64 ] || [ "$target" = arm64-gnu ]; then
            for file do
                readelf -h "$file" | grep -Eq 'Machine:[[:space:]]+AArch64$' ||
                    { echo "Expected AArch64 ELF: $file" >&2; exit 2; }
            done
        fi
        if [ "$target" = mac-x86_64 ]; then
            for file do
                file -b "$file" | grep -Fq x86_64 ||
                    { echo "Expected x86_64 Mach-O: $file" >&2; exit 2; }
            done
        fi
        if [ -d "$dir/window" ]; then
            set -- "$@" "$dir/window/lmx$suffix"
            if [ "$target" = linux ]; then
                set -- "$@" "$dir/window/lmx-gui" "$dir/window/ld-musl-x86_64.so.1"
            elif [ "$platform" = linux ]; then
                set -- "$@" "$dir/window/libSDL3.so.0" "$dir/window/libncfont.so" "$dir/window/libnc_image.so"
            fi
        fi
        chmod 755 "$@"
        if [ "$policy" = arm64-gnu ]; then sh "$here/glibc.sh" "$@"; fi
        if [ "$platform" = mac ]; then
            LMX_VERSION=$LMX_KIT_VERSION sh "$here/macos_launch.sh" "$dir"
            payload="LMX Commander.app"
            find "$payload" lmx -type d -exec chmod 755 {} +
            chmod 755 lmx "$payload/Contents/MacOS/LMX Commander"
            find "$payload" lmx -exec touch -t 200001010000.00 {} +
            find "$payload" lmx -type f -print > "$stage/paths"
        else
            find LMX -exec touch -t 200001010000.00 {} +
            find LMX -type f -print > "$stage/paths"
        fi
        # ZIP has no uid/gid in its standard header. -X drops Unix extra fields.
        sort "$stage/paths" > "$stage/ordered"
        zip -q -X -9 "$stage/out/$name" -@ < "$stage/ordered"
        zip -Tq "$stage/out/$name"
    )
    (
        cd "$stage/out"
        hash=$(digest "$name")
        [ "${#hash}" = 64 ] || exit 2
        printf '%s  %s\n' "$hash" "$name" >> SHA256SUMS
    )
done
[ ! -e "$out" ] && [ ! -L "$out" ] || { echo 'Output appeared during build.' >&2; exit 2; }
mv "$stage/out" "$out"
cat "$out/SHA256SUMS"
