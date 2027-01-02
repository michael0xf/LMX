#!/bin/sh
# The base kit supplies the matching Tool, sources, libraries and X11 assets.
set -eu
[ "$#" = 3 ] || { echo 'usage: sh full.sh HOST_TOOL BASE_KIT NEW_OUTPUT' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
base=$(cd "$2" && pwd)
tool=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
if [ -e "$3" ] || [ -L "$3" ]; then echo "Output already exists: $3" >&2; exit 2; fi
mkdir -p "$(dirname "$3")"
tmp=$(mktemp -d "$(dirname "$3")/.commander.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' HUP INT TERM
test -s "$base/abi/full/link.json"
test -s "$base/LMX-Tool/lmx.wasm"
unset TARGET NC_SDL_CHECK LMX_TEST_AUDIO
sh "$here/translate.sh" "$tool" "$base/LMX-Tool" "$tmp/build"
stage=$tmp/build/wasi
for step in objects posix/build network/build db/build gui/build; do
    sh "$here/$step.sh" "$stage"
done
for view in terminal window; do
    sh "$here/link.sh" "$stage" "$base/abi/full" "$view"
done
if [ "${LMX_CHECK_COMMANDER:-0}" = 1 ]; then
    python3 -B "$here/parity/test_check.py"
    python3 -B "$here/parity/test_runtime.py"
    python3 -B "$here/tty/check.py"
    node --no-addons "$here/posix/portable-check.mjs"
    sh "$here/posix/check.sh"
    sh "$here/network/check.sh" "$stage"
    LMX_WASI_TEST_TLS=1 sh "$here/network/check-transfer.sh" "$base/abi/full"
    sh "$here/db/check.sh" "$stage" "$base/abi/full"
    sh "$here/gui/check.sh" "$stage" "$base/abi/full"
fi
sh "$here/assemble.sh" "$tool" "$base" "$tmp/build" "$tmp/kit"
mv -T "$tmp/kit" "$3"
