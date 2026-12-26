#!/bin/sh
# From the repository root. The program is the one-line LMX entry point.
set -eu
[ "$#" -ge 4 ] || { echo 'check/build.sh TOOL OUT PROGRAM MODULE...' >&2; exit 2; }
tool=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
[ ! -e "$2" ] || { echo "The directory already exists: $2" >&2; exit 2; }
mkdir -p "$2/src/modules" "$2/src/check" "$2/src/process" "$2/product"
out=$(cd "$2" && pwd)
printf '%s\n' "$3" >"$out/program.lm2"
shift 3
lib=lmx-dev/libraries
cp "$lib/check/check.lm2" "$out/src/check/"
cp "$lib/process/process.lm2" "$out/src/process/"
cp "$lib/process/live/live.lm2" "$lib/check/pty/files.lm2" "$lib/door/json/values.lm2" "$out/src/modules/"
for file in "$@"; do
    [ ! -e "$out/src/modules/$(basename "$file")" ] || { echo "Duplicate module $file" >&2; exit 2; }
    cp "$file" "$out/src/modules/"
done
sed 's/packages: modules/packages: modules check process/' docs/com.mtk.map/validation/native/recipe.lm2 > "$out/recipe.lm2"
"$tool" "$out/recipe.lm2" "$out/src" "$out/program.lm2" "$out/product"
. tools/lmx_dev/target_row.sh
. tools/lmx_dev/packages.sh
LMX_LIBRARIES=$PWD/third_party/lmx_c99_compact/vendor
lmx_target "$(dirname "$tool")/lmx.build" "${ATOMIC:-}"
: >"$out/rows"
for pkg in process check; do packages_write "$PWD/$lib/$pkg" "$pkg" "$out/rows" || exit 2; done
packages_apply "$out/rows"
# Use the target's rows, including process.c and cJSON, with no HTTP server.
${CC:-tcc} $CFLAGS -o "$out/product/lmx" "$out/product/lmx.c" $LMX_CSOURCES $LIBS
