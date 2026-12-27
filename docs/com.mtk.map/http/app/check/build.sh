#!/bin/sh
# Builds the http check application: build.sh TOOL OUT, TOOL an LMX tool of this machine, OUT a new folder. The C compiler is $CC (tcc where it is not named),
# ATOMIC the atomic library where the target needs one; TARGET=win takes the Windows rows from another machine, with a win32 compiler in CC. The product is OUT/product/lmx.
# Another application over the package: MODULES its modules and PROGRAM its program, paths from the root of the checkout.
# EXTRA_PACKAGES names libraries under lmx-dev/libraries. BUILD_CATALOGUE=1
# records a self-contained input tree for the application's lmx.rows export.
set -u
[ $# = 2 ] || { echo "build.sh TOOL OUT" >&2; exit 2; }
TOOL=$(cd "$(dirname "$1")" && pwd)/$(basename "$1") || exit 2
[ ! -e "$2" ] || { echo "the folder is there already: $2" >&2; exit 2; }
mkdir -p "$2/src/modules" "$2/product" || exit 2
OUT=$(cd "$2" && pwd)
ROOT=$(cd "$(dirname "$0")/../../../../.." && pwd)
APP=$ROOT/docs/com.mtk.map/http/app
# An application generated outside the checkout may supply a private source root.
sources=${APPLICATION_ROOT:-$ROOT}
unset APPLICATION_ROOT
cp "$APP/http.lm2" "$OUT/src/modules/" || exit 2
for module in ${MODULES-docs/com.mtk.map/http/app/check/site.lm2}; do
    cp "$sources/$module" "$OUT/src/modules/" || exit 2
done
# a package of one file, named as its folder, is read as the Structure of that name: it keeps a folder of its own under src/
own=
for package in ${EXTRA_PACKAGES:-}; do
    from=$ROOT/lmx-dev/libraries/$package
    if [ "$(echo "$from"/*.lm2)" = "$from/$package.lm2" ]; then
        mkdir -p "$OUT/src/$package" && cp "$from/$package.lm2" "$OUT/src/$package/" || exit 2
        own="$own $package"
        continue
    fi
    # wwm is a package of several files: each is a root by its name, taken by `include:` from wwm.lm2; its C modules of bind.sh stand in modules
    if [ "$package" = wwm ]; then
        mkdir -p "$OUT/src/wwm" && cp "$from/"*.lm2 "$OUT/src/wwm/" || exit 2
        sh "$ROOT/docs/com.mtk.map/src/native/bind.sh" "$OUT/src/modules" || exit 2
        own="$own wwm"
        continue
    fi
    cp "$from/"*.lm2 "$OUT/src/modules/" || exit 2
done
recipe=$APP/check/recipe.lm2
program=$sources/${PROGRAM:-docs/com.mtk.map/http/app/check/program.lm2}
if [ -n "$own" ]; then
    sed "s|^    packages: modules|&$own|" "$recipe" > "$OUT/src/recipe.base" || exit 2
    recipe=$OUT/src/recipe.base
fi
if [ "${BUILD_CATALOGUE:-0}" = 1 ]; then
    cp "$program" "$OUT/src/program.lm2" || exit 2
    awk '{print} /^    product:/ {print "    catalogue: \"lmx.rows\""}' "$recipe" > "$OUT/src/recipe.lm2" || exit 2
    recipe=$OUT/src/recipe.lm2
    program=$OUT/src/program.lm2
fi
(cd "$OUT" && "$TOOL" "$recipe" "$OUT/src" "$program" "$OUT/product") > "$OUT/tool.out" 2>&1 || { tail -n 5 "$OUT/tool.out"; exit 3; }
[ "${TARGET:-}" != win ] || uname() { printf 'MINGW\n'; }
. "$ROOT/tools/lmx_dev/target_row.sh"
. "$ROOT/tools/lmx_dev/packages.sh"
LMX_LIBRARIES=$ROOT/third_party/lmx_c99_compact/vendor
export LMX_LIBRARIES
# the flags are the product's where it wrote them, else those the tool was built with, as the acceptance takes them
FLAGS=$OUT/product/lmx.build
[ -f "$FLAGS" ] || FLAGS=$(dirname "$TOOL")/lmx.build
[ -f "$FLAGS" ] || { echo "no lmx.build beside the tool: $FLAGS" >&2; exit 2; }
lmx_target "$FLAGS" "${ATOMIC:-}"
: > "$OUT/rows"
packages_write "$APP" http "$OUT/rows" || exit 2
for package in ${EXTRA_PACKAGES:-}; do
    packages_write "$ROOT/lmx-dev/libraries/$package" "$package" "$OUT/rows" || exit 2
done
# Optional native application dependencies use the same .sources/.defines rows.
if [ -n "${APP_PACKAGE:-}" ]; then
    packages_write "$ROOT/$APP_PACKAGE" "$(basename "$APP_PACKAGE")" "$OUT/rows" || exit 2
fi
# The Dyad source is taken prepared (prepare_dyad.sh in the systems folder): its copy goes into the build folder, and the one source
# row that names the vendored dyad.c is changed to it. Any other way of naming it is refused: the vendored file is never used here.
DYAD_PREPARED=$OUT/prepared/dyad
sh "$ROOT/third_party/lmx_c99_compact/extensions/systems/prepare_dyad.sh" "$LMX_LIBRARIES/dyad/src" "$DYAD_PREPARED" || exit 2
awk -F "$TAB" -v OFS="$TAB" -v from="$LMX_LIBRARIES/dyad/src/dyad.c" -v to="$DYAD_PREPARED/dyad.c" '
    $1 == "source" && $2 == from { $2 = to; n++ }
    { print }
    END { if (n != 1) exit 3 }' "$OUT/rows" > "$OUT/rows.prepared" && mv "$OUT/rows.prepared" "$OUT/rows" ||
    { echo "the http rows do not name the vendored dyad.c exactly once: nothing is built" >&2; exit 2; }
packages_apply "$OUT/rows" "$OUT/product/lmx.c" || exit 2
EXE=
case $(uname -s) in MINGW*|MSYS*|CYGWIN*) EXE=.exe ;; esac
# the C of the libraries stands as it came, so its warnings stay warnings: -Werror is of the C that LMX writes. TinyCC on Linux warns of llhttp_finish, which ends in abort()
VENDOR_FLAGS=
for flag in $CFLAGS; do
    [ "$flag" = -Werror ] || VENDOR_FLAGS="$VENDOR_FLAGS $flag"
done
OBJECTS=
mkdir -p "$OUT/objects" || exit 2
for source in $LMX_CSOURCES; do
    object=$OUT/objects/$(basename "$source" .c).o
    ${CC:-tcc} $VENDOR_FLAGS -c -o "$object" "$source" || exit 4
    OBJECTS="$OBJECTS $object"
done
${CC:-tcc} $CFLAGS -o "$OUT/product/lmx$EXE" "$OUT/product/lmx.c" $OBJECTS $LIBS || exit 4
# an application whose recipe asks `catalogue:` gets its build.sqlite here (tools/lmx_dev/target_row.sh)
lmx_catalogue "$ROOT" "$TOOL" "$OUT/product" || exit 5
echo "built: $OUT/product/lmx$EXE"
