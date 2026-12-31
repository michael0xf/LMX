#!/bin/sh
# Run from Linux with the same local TOOL, NDK, SDL and signing settings
# used by the individual Android builds. Never reuse generated loader code.
set -eu
case ${1:-} in
    ''|--translate-only) ;;
    *) echo 'usage: TOOL=/path/to/lmx sh rebuild-both.sh [--translate-only]' >&2; exit 2 ;;
esac
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d "${TMPDIR:-/tmp}/lmx-android.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
export TOOL=${TOOL:-/home/mtk/k3-tool/lmx}
export FULL_STAGE="$work/full/stage"
NC_SDL=1 LMX_START=full LMX_DB_CLIENTS=0 sh "$here/translate.sh" "$work/full"
test -s "$FULL_STAGE/product/lmx.c"
test -s "$FULL_STAGE/product/lmx.lmx"
[ "${1:-}" != --translate-only ] || exit 0
for abi in arm64-v8a x86_64; do
    sh "$here/build-native.sh" full "$abi" "$work/native"
    sh "$here/build-native.sh" compact "$abi" "$work/native"
done
cd "$here"
sh ./gradlew :app:assembleFullRelease :app:assembleCompactRelease
