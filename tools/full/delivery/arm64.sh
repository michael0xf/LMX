#!/usr/bin/env bash
# Build the first glibc ARM64 kits locally on a native GitHub ARM runner.
# LMX_VERSION=233-r38 bash tools/full/delivery/arm64.sh code-linux-arm64 dist
set -euo pipefail
[[ $# == 2 && $(uname -sm) == 'Linux aarch64' ]] || {
    echo 'Use a native Linux ARM64 runner and specify CODE_DIRECTORY OUTPUT' >&2
    exit 2
}
[[ $LMX_VERSION =~ ^[0-9]+-r[0-9]+$ ]]
code=$(realpath -e "$1")
out=$(realpath -m "$2")
[[ ! -e $out && ! -L $2 && -f $code/contents.json ]]
cd "$(dirname "$0")/../../.."
export LC_ALL=C TZ=UTC SOURCE_DATE_EPOCH=946684800 HOSTCC=gcc CC=gcc
export LMX_DB_JOBS=3 JOBS=3
unset LMX_APP_DIR LMX_KIT_HOME LMX_TEST_RELEASE SDL_RUNTIME LMX_KIT_WINDOW
ulimit -s 65536
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
kit=docs/com.mtk.map/http/network/kit
install=$PWD/lmx-dev/libraries/install
export INSTALL_LIST="$install/modules.v2.lmx" INSTALL_PUB="$install/modules.v2.pub"
export INSTALL_CA_FILE="$work/ca/mozilla.pem" INSTALL_CA_NOTICE="$work/ca/ca-roots.txt"
export EMBEDDED_VERSION="${LMX_VERSION/-r/-abi1-r}"
export LMX_DB_BUILD="$work/db"
target=linux-arm64-gnu

# This job receives the verified code-linux-arm64 artifact from the workflow.
# Recheck the actual files and run a function from the stripped image on ARM.
python3 -B - "$code" <<'PY'
import ctypes
import json
from pathlib import Path
import sys
from tools.full.identifiers import validate_files

path = Path(sys.argv[1])
if any(p.is_symlink() for p in path.rglob('*')):
    raise ValueError('Unexpected symlink in code-linux-arm64')
validate_files(path, 'linux-arm64', json.loads((path / 'contents.json').read_text()))
image = ctypes.CDLL(str(path / 'liblmx_full.so'))
if image.sqlite3_libversion_number() < 3000000 or image.ZSTD_versionNumber() <= 0:
    raise ValueError('Unexpected SQLite or Zstandard version')
PY
sh "$install/https/release-ca.sh" "$work/ca"
echo 'fe8eb25d5eab571c7e7b33c43827611eabd575531c242cac147164a91d36eeec  seed/linux/lmx.lmx' | sha256sum -c -
mkdir "$work/tool" "$work/inputs"
cp seed/linux/lmx.{c,lmx,build} "$work/tool/"
sh tools/lmx_dev/about.sh "$work/tool/lmx_about.h"
source tools/lmx_dev/target_row.sh
tool=$work/tool/lmx
lmx_target "$tool.build" ""
gcc $CFLAGS -I"$work/tool" -o "$tool" tools/lmx_dev/tool_main.c $LIBS
"$tool" about | cmp LICENSE -

# Build the Compact ABI once and use the very same bytes in both Full kits.
bash tools/platforms/desktop-abi.sh "$tool" linux "$work/sdk"
sdk=LMX-Embedded-$EMBEDDED_VERSION-$target
python3 -B tools/platforms/compact-clients.py "$work/sdk/$sdk.zip" "$LMX_VERSION" "$work/clients"
unzip -q "$work/sdk/$sdk.zip" -d "$work/extracted"
bash tools/platforms/attach-abi.sh "$work/extra/LMX/abi" "$work/extracted/LMX-Embedded" flat
mv "$work"/clients/*/*.zip "$work/inputs/"

# The x86 terminal repacker uses static musl. Build each launcher natively
# with its matching manifest and keep the glibc import audit on both kits.
for window in 0 1; do
    stem=LMX-$LMX_VERSION-$target
    dest=$work/inputs/$stem.zip
    if [[ $window == 0 ]]; then dest=$work/inputs/LMX-Terminal-$LMX_VERSION-$target.zip; fi
    RELEASE_TARGET=arm64-gnu LMX_KIT_WINDOW=$window sh "$kit/release.sh" "$tool" "$work/base$window"
    (cd "$work/base$window"; sha256sum -c SHA256SUMS)
    mv "$work/base$window/$stem.zip" "$dest"
    (cd "$work/extra"; find LMX -type f | sort | zip -q -X -9 "$dest" -@)
done

python3 -B tools/platforms/source-kit.py "$work/compact/core"
python3 -B tools/platforms/source-kit.py "$work/full/core" --full
bash tools/platforms/kit-tool.sh linux-arm64 "$work/full/LMX-Tool"
cp -R "$work/full/LMX-Tool" "$work/compact/LMX-Tool"
mkdir -p "$work/full/abi"
cp -R "$code" "$work/full/abi/full"
python3 -B - "$work" <<'PY'
from pathlib import Path
import runpy
import sys

sys.path.insert(0, 'tools/platforms')
package = runpy.run_path('tools/platforms/release-kits.py')['package']
work = Path(sys.argv[1])
inputs = sorted((work / 'inputs').glob('LMX-*.zip'))
if len(inputs) != 5:
    raise ValueError('Expected exactly five ARM64 kits')
for src in inputs:
    client = src.with_name(src.name.replace('LMX-', 'LMX-Compact-', 1))
    package('linux-arm64', src, client, work, work / 'dist')
PY

# Exercise the final archives, including their shared runtime and the exact
# deployed publisher list. Use a fresh directory for every client.
mkdir "$work/mirror"
cp "$INSTALL_LIST" "$work/mirror/modules.lmx"
for dir in "$work"/dist/*; do
    (cd "$dir"; sha256sum -c SHA256SUMS)
    zip=$dir/$(basename "$dir").zip
    unzip -tqq "$zip"
    unpack=$(mktemp -d "$work/test.XXXXXXXX")
    unzip -q "$zip" -d "$unpack"
    case $(basename "$zip") in
        LMX-Embedded-*) loader=$unpack/LMX-Embedded ;;
        LMX-Compact-*) loader=$unpack/LMX; test ! -e "$loader/abi/full" ;;
        *)
            loader=$unpack/LMX/abi
            diff -qr "$code" "$loader/full"
            "$unpack/LMX/lmx" check
            "$unpack/LMX/lmx" about | cmp LICENSE -
            "$unpack/LMX/terminal/lmx" --db-clients | grep -E '^MySQL .*PostgreSQL .*MongoDB '
            if [[ $(basename "$zip") == LMX-Terminal-* ]]; then
                test ! -e "$unpack/LMX/window"
            else
                test -x "$unpack/LMX/window/lmx"
            fi ;;
    esac
    cmp "$loader/liblmx.so" "$work/extracted/LMX-Embedded/liblmx.so"
    "$loader/lmx-cli" check
    LMX_APP_DIR="$loader" "$loader/lmx-cli" install list --from "$work/mirror" --yes > "$unpack/list"
    grep -F ', target linux-arm64-gnu' "$unpack/list"
    cmp "$INSTALL_LIST" "$loader/data/modules/modules.v2.lmx"
    rm -rf "$unpack"
done
mv "$work/dist" "$out"
