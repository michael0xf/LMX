#!/bin/sh
# sh pair/build.sh TOOL OUT. For a Windows cross-build set TARGET=win CC=...
set -eu
[ "$#" = 2 ] || { echo 'usage: sh pair/build.sh TOOL OUT' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
network=$(cd "$here/.." && pwd -P)
root=$(cd "$network/../../../.." && pwd -P)
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
mkdir -p "$2"
out=$(cd "$2" && pwd -P)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
lib=$root/lmx-dev/libraries
modules=$work/src/modules
mkdir -p "$modules" "$work/src/crypto" "$work/objects" "$work/product"
. "$root/tools/lmx_dev/target_row.sh"
. "$root/tools/lmx_dev/packages.sh"
host=$(packages_machine)
target=${TARGET:-$host}
row=$(dirname "$tool")/lmx.build
suffix=
set --
case $target in
    linux|mac)
        [ "$host" = "$target" ] || exit 2
        cp "$network/../shared/secure/keys.lm2" "$modules/"
        cp "$here/posix.lm2" "$modules/files.lm2" ;;
    win)
        suffix=.exe
        if [ "$host" != win ]; then
            grep -q '^win.switches=' "$row" || exit 2
            sed -n 's/^win\./default./p' "$row" >"$work/cross.build"
            row=$work/cross.build
            packages_machine() { printf 'win'; }
        fi
        set -- -municode "$network/win/pins_advapi32.def" -lws2_32
        cp "$here/win.lm2" "$modules/files.lm2" ;;
    *) exit 2 ;;
esac
cp "$lib/crypto/crypto.lm2" "$work/src/crypto/"
cp "$network/../../rights/sodium.lm2" "$here/pair.lm2" "$modules/"
sed 's/^    packages: modules$/& crypto/' "$network/../../validation/native/recipe.lm2" >"$work/recipe.lm2"
printf '%s\n' 'MachinePair.start\run()' >"$work/program.lm2"
"$tool" "$work/recipe.lm2" "$work/src" "$work/program.lm2" "$work/product"
if [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
    ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
fi
LMX_LIBRARIES=$root/third_party/lmx_c99_compact/vendor
lmx_target "$row" "${ATOMIC:-}"
case $target in
    mac) CC=${CC:-clang}; CFLAGS="$CFLAGS -D_DARWIN_C_SOURCE" ;;
    *) CC=${CC:-tcc} ;;
esac
: >"$work/rows"
packages_write "$lib/crypto" crypto "$work/rows" || exit 2
packages_apply "$work/rows" || exit 2
# Vendor headers and sources have a different diagnostic policy.
vendor_flags=
for flag in $CFLAGS; do [ "$flag" = -Werror ] || vendor_flags="$vendor_flags $flag"; done
for source in $LMX_CSOURCES; do
    object=$work/objects/$(basename "$source" .c).o
    "$CC" $vendor_flags -std=c99 -c "$source" -o "$object"
done
"$CC" $CFLAGS -std=c99 -I"$here" -I"$network/win" -I"$lib/wwm" \
    -I"$network/../../lmx_commander/native" -I"$work/product" \
    "$here/entry.c" "$work"/objects/*.o "$@" $LIBS -o "$work/mix-pair$suffix"
mv -f "$work/product/lmx.lmx" "$out/mix-pair.lmx"
mv -f "$work/mix-pair$suffix" "$out/mix-pair$suffix"
echo "built $out/mix-pair$suffix"
