#!/bin/sh
# Run on x86-64 Linux (Linux and Windows) or natively on a Mac.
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
case "$(uname -s):$(uname -m)" in
    Linux:aarch64)
        targets=arm64; hostcc=${HOSTCC:-${CC:-cc}}; ARM64_CC=${ARM64_CC:-musl-gcc} ;;
    Linux:x86_64)
        targets="linux win"; MUSL_CC=${MUSL_CC:-musl-gcc}; hostcc=${HOSTCC:-${CC:-tcc}}
        if [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
            export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
        fi ;;
    Darwin:arm64|Darwin:x86_64)
        export MACOSX_DEPLOYMENT_TARGET=11.0
        targets=mac; hostcc=${HOSTCC:-${CC:-clang}} ;;
    *) echo 'Build on x86-64 or ARM64 Linux or macOS.' >&2; exit 2 ;;
esac
if [ -n "${RELEASE_TARGET:-}" ]; then
    case "$targets:$RELEASE_TARGET" in
        "linux win:linux"|"linux win:win"|"linux win:static"|"linux win:arm64"|arm64:arm64|mac:mac) targets=$RELEASE_TARGET ;;
        *) echo 'Unavailable target on this host.' >&2; exit 2 ;;
    esac
fi
case ${LMX_KIT_WINDOW:-0} in
    0) ;;
    1)
        if [ "${LMX_NO_GRAPHICS:-0}" = 1 ]; then
            LMX_KIT_WINDOW=0
        else
            case $targets in
                linux|mac) ;;
                win) [ -n "${SDL_RUNTIME:-}" ] || { echo 'Set SDL_RUNTIME to the Windows runtime.' >&2; exit 2; } ;;
                *) echo 'Select one desktop RELEASE_TARGET for LMX_KIT_WINDOW=1.' >&2; exit 2 ;;
            esac
        fi ;;
    *) echo 'LMX_KIT_WINDOW must be 0 or 1.' >&2; exit 2 ;;
esac
if [ "$targets" = arm64 ]; then
    ARM64_CC=${ARM64_CC:-aarch64-linux-musl-gcc}
    command -v "$ARM64_CC" >/dev/null || { echo 'Set ARM64_CC to an ARM64 Linux musl compiler.' >&2; exit 2; }
    [ "${LMX_DB_CLIENTS:-0}" = 0 ] || { echo 'The ARM64 musl kit includes SQLite only.' >&2; exit 2; }
    export LMX_DB_CLIENTS=0
fi
case " $targets " in
    *" linux "*|*" static "*|*" arm64 "*) command -v readelf >/dev/null || { echo 'Install readelf (binutils).' >&2; exit 2; } ;;
esac
if [ "$targets" = static ]; then
    command -v "$MUSL_CC" >/dev/null || { echo 'Install musl-gcc or set MUSL_CC.' >&2; exit 2; }
fi
for required in zip unzip "$hostcc"; do
    command -v "$required" >/dev/null || { echo "Missing build command: $required" >&2; exit 2; }
done
case " $targets " in
    *" win "*) command -v objdump >/dev/null || { echo "Install objdump (binutils)." >&2; exit 2; } ;;
esac
case " $targets " in
    *" win "*) command -v "${WINDOWS_CC:-x86_64-win32-tcc}" >/dev/null || {
        echo 'Set WINDOWS_CC to the Windows x64 cross compiler.' >&2; exit 2; } ;;
esac
. "$here/digest.sh"
# Published kits always carry the interpreter, including when the caller
# normally builds the compact development version.
export LMX_KIT_VERSION="$version" LMX_START=full HOSTCC="$hostcc"
stage=$(mktemp -d "$parent/.commander.XXXXXXXX")
trap 'rm -rf "$stage"' EXIT
trap 'exit 1' HUP INT TERM
mkdir "$stage/out"
sh "$here/portability/build.sh" "$tool" "$stage/guard"
for target in $targets; do
    platform=$target
    policy=$target
    case "$target" in
        arm64) system=linux-arm64; cc=$ARM64_CC; suffix=; platform=linux; policy=static ;;
        static) system=linux-musl-x86_64; cc=$MUSL_CC; suffix=; platform=linux ;;
        linux) system=linux-x86_64; cc=$hostcc; suffix= ;;
        win) system=windows-x64; cc=${WINDOWS_CC:-x86_64-win32-tcc}; suffix=.exe ;;
        mac) system=macos-$(uname -m); cc=$hostcc; suffix= ;;
    esac
    unset LMX_KIT_NO_ATOMIC
    if [ "$platform" = linux ]; then
        set --
        if [ "$policy" = static ]; then set -- -static; fi
        probe=atomics
        if [ "$target" = arm64 ]; then probe=arm64; fi
        if "$cc" "$@" -std=c99 "$here/portability/$probe.c" -o "$stage/link" 2>"$stage/link.log"; then
            export LMX_KIT_NO_ATOMIC=1
        elif [ "$policy" = static ]; then
            cat "$stage/link.log" >&2
            echo "The static compiler must provide the atomic operations." >&2
            exit 2
        else
            echo "Using libatomic for $cc" >&2
        fi
    fi
    edition=LMX-Commander
    if [ "${LMX_KIT_WINDOW:-0}" = 1 ]; then edition=LMX-Commander-Window; fi
    name="$edition-$LMX_KIT_VERSION-$system.zip"
    echo "Building $name"
    mkdir "$stage/$target"
    dir=$stage/$target/LMX-Commander
    set -- "$tool" "$dir"
    if [ "${LMX_KIT_WINDOW:-0}" = 1 ]; then
        if [ "$target" = win ]; then
            set -- "$@" "$SDL_RUNTIME"
        else
            TOOL="$tool" CC="$hostcc" sh "$here/window.sh" --runtime "$stage/runtime"
            set -- "$@" "$stage/runtime"
        fi
    fi
    LMX_KIT_CC="$cc" LMX_KIT_TARGET="$policy" TARGET="$platform" CC="$here/release-cc.sh" \
        sh "$here/build.sh" -- "$@"
    sh "$here/portability/inspect.sh" "$stage/guard/driver/product/lmx" "$policy" "$dir"
    (
        cd "$stage/$target"
        find LMX-Commander -type d -exec chmod 755 {} +
        find LMX-Commander -type f -exec chmod 644 {} +
        set -- "$dir/mix$suffix" "$dir/terminal/lmx_commander$suffix" "$dir/tree/lmx$suffix" \
            "$dir/client/lmx$suffix" "$dir/pair/mix-pair$suffix" "$dir/check/lmx$suffix"
        if [ "$target" = arm64 ]; then
            for file do
                readelf -h "$file" | grep -Eq 'Machine:[[:space:]]+AArch64$' ||
                    { echo "Expected AArch64 ELF: $file" >&2; exit 2; }
            done
        fi
        if [ -d "$dir/window" ]; then
            set -- "$@" "$dir/window/lmx_commander$suffix"
            if [ "$target" = linux ]; then
                set -- "$@" "$dir/window/libSDL3.so.0" "$dir/window/libncfont.so" "$dir/window/libnc_image.so"
            fi
        fi
        chmod 755 "$@"
        if [ "$target" = linux ]; then sh "$here/glibc.sh" "$@"; fi
        find LMX-Commander -exec touch -t 200001010000.00 {} +
        # ZIP has no uid/gid in its standard header. -X drops Unix extra fields.
        find LMX-Commander -type f -print > "$stage/paths"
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
