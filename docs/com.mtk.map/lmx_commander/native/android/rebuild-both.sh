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
export FULL_STAGE="$work/full/stage" COMPACT_STAGE="$work/compact/stage" LOADER_STAGE="$work/loader"
NC_SDL=1 LMX_START=full LMX_DB_CLIENTS=0 sh "$here/translate.sh" "$work/full"
NC_SDL=1 LMX_START=compact LMX_DB_CLIENTS=0 sh "$here/translate.sh" "$work/compact"
sh "$here/translate-loader.sh" "$LOADER_STAGE"
test -s "$FULL_STAGE/product/lmx.c"
test -s "$FULL_STAGE/product/lmx.lmx"
test -s "$COMPACT_STAGE/product/lmx.c"
test -s "$COMPACT_STAGE/product/lmx.lmx"
test -s "$LOADER_STAGE/embedded.c"
[ "${1:-}" != --translate-only ] || exit 0
for abi in arm64-v8a x86_64; do
    sh "$here/build-native.sh" full "$abi" "$work/native"
    sh "$here/build-native.sh" compact "$abi" "$work/native"
    sh "$here/build-native.sh" loader "$abi" "$work/native"
done
cd "$here"
sh ./gradlew :app:assembleFullRelease :app:assembleCompactRelease :app:assembleLoaderRelease
