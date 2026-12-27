#!/bin/sh
# From the checkout root. TOOL OUT PROGRAM MODULE... (modules include the test).
set -eu
[ "$#" -ge 4 ] || { echo 'pty/build.sh TOOL OUT PROGRAM MODULE...' >&2; exit 2; }
tool=$(realpath "$1")
[ ! -e "$2" ] || { echo "The directory already exists: $2" >&2; exit 2; }
mkdir -p "$2/src/modules" "$2/src/check" "$2/product"
out=$(cd "$2" && pwd)
program=$3
shift 3
here=$(cd "$(dirname "$0")" && pwd)
base=docs/com.mtk.map
vt=$PWD/third_party/lmx_c99_compact/vendor/libvterm
zip=
for module in "$@"; do
    if [ "$(basename "$module")" = archive.lm2 ]; then
        zip=$vt/../miniz
        cp "$here/zip.lm2" "$out/src/modules/"
    fi
done
cp "$here/local.lm2" "$here/compare.lm2" "$here/pty.lm2" "$here/files.lm2" "$base/lmx_commander/ports/vterm.lm2" "$@" "$out/src/modules/"
cp lmx-dev/libraries/check/check.lm2 "$out/src/check/check.lm2"
sed 's/packages: modules/packages: modules check/' "$base/validation/native/recipe.lm2" > "$out/recipe.lm2"
printf '%s\n' "$program" > "$out/program.lm2"
"$tool" "$out/recipe.lm2" "$out/src" "$out/program.lm2" "$out/product"
. tools/lmx_dev/target_row.sh
lmx_target "$(dirname "$tool")/lmx.build" "${ATOMIC:-}"
set --
if [ -n "$zip" ]; then
    set -- -Idocs/core_catalog/examples -I"$zip" "$zip"/miniz*.c
fi
if [ -f "$out/src/modules/transcript.lm2" ] || [ -f "$out/src/modules/mcp_probe.lm2" ] || [ -f "$out/src/modules/mix_session.lm2" ]; then
    set -- "$@" lmx-dev/libraries/process/process.c
fi
"${CC:-tcc}" $CFLAGS -std=c99 -I"$here" -I"$base/lmx_commander/native" -I"$vt/include" -I"$vt/../cjson" -Ilmx-dev/libraries/process \
    -o "$out/product/lmx" "$out/product/lmx.c" "$vt/src/"*.c "$vt/../cjson/cJSON.c" "$@" $LIBS
