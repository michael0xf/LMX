#!/bin/sh
# sh build.sh TOOL NEW_DIRECTORY [standalone check program and its extra modules]
set -eu
# macOS 11 and 12 lack the standalone realpath utility.
if ! command -v realpath >/dev/null; then
    realpath() {
        if [ -d "$1" ]; then (cd "$1" && pwd -P)
        else echo "$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")"; fi
    }
fi
[ "$#" -ge 2 ] || exit 2
tool=$(realpath "$1")
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../.." && pwd)
test ! -e "$2" || { echo "Use a new build directory" >&2; exit 2; }
mkdir -p "$2/product" "$2/src/modules" "$2/obj"
out=$(realpath "$2")
shift 2
modules=$out/src/modules
app=$root/docs/com.mtk.map/http/app
cd "$root"
lib=$root/lmx-dev/libraries
cp "$app/http.lm2" "$app/../address.lm2" "$lib/door/json/values.lm2" \
    "$here/../../../rights/"*.lm2 "$modules/"
# wwm is a package of several files, in its own folder
mkdir "$out/src/wwm" && cp "$lib/wwm/"*.lm2 "$out/src/wwm/"
sh docs/com.mtk.map/src/native/bind.sh "$modules"
if [ "$#" -gt 0 ]; then
    program=$(realpath "$1")
    shift
    for module in "$@"; do
        # A caller may substitute a WWM source, e.g. the temporary
        # checkpoint in check_receipt_memory.sh. Keep its package root.
        if [ -f "$out/src/wwm/$(basename "$module")" ]; then
            cp "$module" "$out/src/wwm/"
        else
            cp "$module" "$modules/"
        fi
    done
else
    program=$here/program.lm2
    for module in "$here/"*.lm2; do
        if [ "$module" != "$program" ]; then cp "$module" "$modules/"; fi
    done
fi
mkdir "$out/src/door" "$out/src/crypto"
cp "$lib/crypto/crypto.lm2" "$out/src/crypto/"
cp "$lib/door/door.lm2" "$out/src/door/"
sed 's/^    packages: modules$/& door crypto wwm/' "$app/check/recipe.lm2" > "$out/recipe.lm2"
(cd "$out" && "$tool" "$out/recipe.lm2" "$out/src" "$program" "$out/product")
. tools/lmx_dev/target_row.sh
. tools/lmx_dev/packages.sh
LMX_LIBRARIES=$root/third_party/lmx_c99_compact/vendor
if [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
    ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
fi
flags=$out/product/lmx.build
if [ ! -f "$flags" ]; then flags=$tool.build; fi
lmx_target "$flags" "${ATOMIC:-}"
if [ "$(uname -s)" = Darwin ]; then CFLAGS="$CFLAGS -D_DARWIN_C_SOURCE"; fi
: > "$out/rows"
set +e
packages_write "$app" http "$out/rows" || exit 2
packages_write "$lib/door" door "$out/rows" || exit 2
packages_write "$lib/crypto" crypto "$out/rows" || exit 2
packages_write "$lib/wwm" wwm "$out/rows" || exit 2
packages_write "$app/../network" network "$out/rows" || exit 2
sh "$app/prepare.sh" "$LMX_LIBRARIES" "$out/prepared/dyad" "$out/rows" || exit 2
packages_apply "$out/rows" || exit 2
set -e
CC=${CC:-tcc}
objects=
vendor_flags=
for flag in $CFLAGS; do
    [ "$flag" = -Werror ] || vendor_flags="$vendor_flags $flag"
done
for src in $LMX_CSOURCES; do
    obj=$out/obj/$(basename "$src").o
    "$CC" $vendor_flags -c "$src" -o "$obj"
    objects="$objects $obj"
done
"$CC" $CFLAGS -std=c99 \
    -I"$here" -I"$root/docs/com.mtk.map/lmx_commander/native" -o "$out/product/lmx" \
    "$out/product/lmx.c" $objects $LIBS
echo "built $out/product/lmx"
