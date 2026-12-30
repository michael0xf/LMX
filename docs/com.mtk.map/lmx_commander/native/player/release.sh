#!/bin/sh
# One flat app archive for the installer's player entry. No wrapping folder.
set -eu
export LC_ALL=C TZ=UTC COPYFILE_DISABLE=1
unset ZIP ZIPOPT UNZIP UNZIPOPT ZIPINFO ZIPINFOOPT LMX_TEST_AUDIO
umask 022
player=$(cd "$(dirname "$0")" && pwd -P)
kit=$(cd "$player/../../../http/network/kit" && pwd -P)
root=$(cd "$kit/../../../../.." && pwd -P)
. "$player/../build_options.sh"
. "$kit/digest.sh"
[ "$#" = 2 ] || { echo 'usage: LMX_VERSION=VERSION sh player/release.sh [nographics] [noaudio] TOOL OUT' >&2; exit 2; }
version=${LMX_VERSION:-}
case "$version" in ''|[!a-zA-Z0-9]*|*[!a-zA-Z0-9._-]*) echo 'Set LMX_VERSION explicitly.' >&2; exit 2 ;; esac
[ "${#version}" -le 64 ] || exit 2
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
mkdir -p "$2"
out=$(cd "$2" && pwd -P)
case $(uname -s) in
    Darwin) host=mac ;;
    Linux) host=linux ;;
    MINGW*|MSYS*|CYGWIN*) host=win ;;
    *) exit 2 ;;
esac
target=${TARGET:-$host}
native_target=$target
suffix=
case "$target" in
    linux)
        native_target=host
        case $(uname -m) in
            x86_64) system=linux-x86_64 ;;
            aarch64|arm64) system=linux-arm64 ;;
            *) exit 2 ;;
        esac
        cc=${CC:-gcc} ;;
    mac) system=macos-$(uname -m); cc=${CC:-gcc} ;;
    win)
        system=windows-x64; suffix=.exe
        if [ "$host" = win ]; then cc=${CC:-gcc}; else cc=${WINDOWS_CC:-x86_64-w64-mingw32-gcc}; fi ;;
    *) exit 2 ;;
esac
. "$kit/release-gcc.sh"
require_release_gcc "$cc" || exit 2
name=LMX-Player-$version-$system.zip
if [ -e "$out/$name" ] || [ -L "$out/$name" ]; then echo "$name already exists" >&2; exit 2; fi
stage=$(mktemp -d "$out/.release.XXXXXXXX")
trap 'rm -rf "$stage"' EXIT
trap 'exit 1' HUP INT TERM
cd "$root"
unset LMX_KIT_NO_ATOMIC
if [ "$target" = linux ] && "$cc" -std=c99 "$kit/portability/atomics.c" -o "$stage/link" 2>"$stage/link.log"; then
    export LMX_KIT_NO_ATOMIC=1
fi
CC="$kit/release-cc.sh" LMX_KIT_CC="$cc" LMX_KIT_TARGET="$native_target" \
    sh "$player/build.sh" "$tool" "$stage/app"
cd "$stage/app"
exe=lmx_player$suffix
if [ "$target" = linux ]; then sh "$kit/glibc.sh" "$exe"; fi
chmod 755 "$exe"
chmod 644 lmx_player.lmx licenses/*
touch -t 200001010000.00 "$exe" lmx_player.lmx licenses/*
zip -Xq9 "$stage/$name" "$exe" lmx_player.lmx licenses/*
zip -Tq "$stage/$name"
if [ "$target" = "$host" ]; then
    unzip -q "$stage/$name" -d "$stage/check"
    "$stage/check/$exe" --check
    "$stage/check/$exe" about > "$stage/notice"
    cmp "$stage/notice" "$root/LICENSE"
fi
hash=$(digest "$stage/$name")
[ "${#hash}" = 64 ] || exit 2
mv "$stage/$name" "$out/$name"
printf '%s  %s\n' "$hash" "$name"
