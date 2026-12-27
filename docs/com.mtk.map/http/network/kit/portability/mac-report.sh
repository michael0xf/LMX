#!/bin/sh
# Collect native inputs for review even when a new dependency is not allowed.
# Do not run the program or produce a kit, update the policy or call release.sh.
set -eu
export LC_ALL=C TZ=UTC SOURCE_DATE_EPOCH=946684800 MACOSX_DEPLOYMENT_TARGET=11.0
[ "$#" = 2 ] || { echo 'usage: LMX_VERSION=VERSION sh mac-report.sh TOOL NEW_DIRECTORY' >&2; exit 2; }
case "$(uname -s):$(uname -m)" in
    Darwin:arm64|Darwin:x86_64) ;;
    *) echo 'Collect Mach-O imports on a Mac.' >&2; exit 2 ;;
esac
case ${LMX_VERSION:-} in
    ''|[!A-Za-z0-9]*|*[!A-Za-z0-9._-]*) echo 'Set LMX_VERSION explicitly.' >&2; exit 2 ;;
esac
[ "${#LMX_VERSION}" -le 64 ] || exit 2
[ ! -e "$2" ] && [ ! -L "$2" ] || { echo 'Use a new output directory.' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../../../.." && pwd -P)
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
parent=$(cd "$(dirname "$2")" && pwd -P)
out=$parent/$(basename "$2")
work=$(mktemp -d "$parent/.mac-symbols.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
mkdir "$work/report"
cd "$root"
export HOSTCC=${HOSTCC:-${CC:-clang}} LMX_KIT_VERSION="$LMX_VERSION" LMX_START=full
export TARGET=mac LMX_KIT_TARGET=mac LMX_KIT_CC="$HOSTCC" CC="$here/../release-cc.sh"
unset LMX_KIT_NO_ATOMIC
sh "$here/../build.sh" "$tool" "$work/kit"
{
    printf 'LMX Commander %s, macOS %s, %s\n' "$LMX_KIT_VERSION" "$(sw_vers -productVersion)" "$(uname -m)"
    "$HOSTCC" --version | head -n 1
    xcrun --show-sdk-version
} >"$work/report/README.txt"
for app in mix terminal/lmx_commander tree/lmx client/lmx pair/mix-pair check/lmx; do
    file=$(printf '%s' "$app" | tr / _)
    otool -L "$work/kit/$app" > "$work/libraries"
    printf '%s:\n' "$app" >>"$work/report/libraries.txt"
    sed '1d' "$work/libraries" >> "$work/report/libraries.txt"
    nm -u -j "$work/kit/$app" > "$work/report/$file.txt"
    [ -s "$work/report/$file.txt" ] || exit 1
done
[ ! -e "$out" ] && [ ! -L "$out" ] || exit 2
mv "$work/report" "$out"
echo "Measurements only, no release: $out"
