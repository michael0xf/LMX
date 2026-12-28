#!/bin/sh
set -eu
. "$(dirname "$0")/../build_options.sh"
require_graphics
[ "$#" -ge 2 ] && [ "$#" -le 4 ] || { echo 'Usage: sh gui/image_check.sh TOOL RUNTIME_DIR [--small|--boundary|--fixtures OUT]' >&2; exit 2; }
tool=$(realpath "$1")
runtime=$(cd "$2" && pwd -P)
mode=${3:---normal}
dest=$PWD
case "$mode" in
    --normal|--boundary|--small) [ "$#" -le 3 ] || exit 2 ;;
    --fixtures) [ "$#" = 4 ] || exit 2; dest=$(cd "$4" && pwd -P) ;;
    *) echo 'Invalid image test mode' >&2; exit 2 ;;
esac
here=$(cd "$(dirname "$0")" && pwd -P)
native=$(cd "$here/.." && pwd -P)
cd "$native/../../../.."
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
trap 'exit 1' INT TERM HUP
mkdir -p "$out/src/modules" "$out/src/check" "$out/product"
lib=lmx-dev/libraries
cp "$here/image_check.lm2" "$lib/check/pty/files.lm2" "$out/src/modules/"
cp "$lib/check/check.lm2" "$out/src/check/"
sed 's/packages: modules/packages: modules check/' docs/com.mtk.map/validation/native/recipe.lm2 > "$out/recipe.lm2"
printf '%s\n' 'ImageCheck.start\run()' > "$out/program.lm2"
"$tool" "$out/recipe.lm2" "$out/src" "$out/program.lm2" "$out/product"
. tools/lmx_dev/target_row.sh
lmx_target "$tool.build" "${ATOMIC:-}"
set -- -L"$runtime" -lnc_image
case $(uname -s) in
    MINGW*|MSYS*|CYGWIN*)
        printf '%s\n' 'LIBRARY nc_image.dll' EXPORTS nc_image_decode nc_image_decode_page nc_image_free nc_image_encode nc_image_release nc_image_decode_source nc_image_encode_source > "$out/nc_image.def"
        set -- "$out/nc_image.def" ;;
esac
"${CC:-tcc}" $CFLAGS -std=c99 -I"$native" -I"$lib/process" -Ithird_party/lmx_c99_compact/vendor/cjson -o "$out/product/lmx" "$out/product/lmx.c" "$@" $LIBS
cd "$dest"
PATH="$runtime:$PATH" LD_LIBRARY_PATH="$runtime" DYLD_LIBRARY_PATH="$runtime" CHECK_IMAGE="$mode" "$out/product/lmx" < "$here/images.txt"
