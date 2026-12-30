#!/bin/sh
# TOOL, new folder, optional directory of *target* SDL3 runtime files.
set -eu
. "$(dirname "$0")/../../../lmx_commander/native/build_options.sh"
[ "$#" = 2 ] || [ "$#" = 3 ] || { echo 'usage: sh kit/build.sh [--no-graphics] [--no-audio] TOOL OUT [SDL_RUNTIME]' >&2; exit 2; }
if [ "${LMX_NO_GRAPHICS:-0}" = 1 ]; then set -- "$1" "$2"; fi
here=$(cd "$(dirname "$0")" && pwd -P)
network=$(cd "$here/.." && pwd -P)
cmd=$network/../../lmx_commander/native
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
[ ! -e "$2" ] || { echo 'Use a new output directory.' >&2; exit 2; }
case $(uname -s) in
    Darwin) host=mac ;;
    MINGW*|MSYS*|CYGWIN*) host=win ;;
    Linux) host=linux ;;
    *) exit 2 ;;
esac
TARGET=${TARGET:-$host}
if [ "$TARGET" != "$host" ] && [ "$TARGET" != win ]; then exit 2; fi
if [ "$TARGET" = mac ]; then CC=${CC:-clang}
elif [ "$TARGET" != "$host" ]; then CC=${CC:-x86_64-win32-tcc}; HOSTCC=${HOSTCC:-tcc}; export HOSTCC
else CC=${CC:-tcc}
fi
export CC TARGET
unset LMX_BUNDLED_MUSL NC_SDL NC_SDL_CHECK NC_MIRROR_RUNTIME LMX_COMPARE_FRAME LMX_TEST_AUDIO BUILD_NETWORK_TEST
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
sh "$network/pair/build.sh" "$tool" "$work/pair"
if [ "$TARGET" = win ]; then
    sh "$network/win/owners.sh" "$tool" "$work/net" tree
else
    sh "$network/build.sh" "$tool" "$work/net" tree
    sh "$network/client.sh" "$tool" "$work/net/client"
fi
sh "$cmd/build.sh" "$tool" "$work/terminal"
if [ "$#" = 3 ]; then
    mkdir "$work/window"
    sh "$here/runtime.sh" -- "$3" "$work/window"
    if [ "${LMX_KIT_TARGET:-}" = linux ]; then
        # Alpine DSOs refer to musl by this soname. At execution the
        # loader supplies libc itself. The symlink is for GNU ld only.
        ln -s ld-musl-x86_64.so.1 "$work/window/libc.musl-x86_64.so.1"
        LMX_BUNDLED_MUSL=1 NC_SDL=1 sh "$cmd/build.sh" "$tool" "$work/window"
    elif [ "$TARGET" = mac ]; then
        # miniaudio and apps_mac.m need Apple clang; GNU GCC has no blocks or ARC.
        NC_SDL=1 CC=clang sh "$cmd/build.sh" "$tool" "$work/window"
    else
        NC_SDL=1 sh "$cmd/build.sh" "$tool" "$work/window"
    fi
fi
if [ -n "${LMX_KIT_VERSION:-}" ]; then
    sh "$here/selfcheck/build.sh" "$tool" "$work/check"
fi
sh "$here/pack.sh" -- "$2" "$work"
