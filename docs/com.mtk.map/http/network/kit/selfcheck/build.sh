#!/bin/sh
# A separate check program shipped with the kit.
set -eu
[ "$#" = 2 ] || { echo 'usage: sh selfcheck/build.sh TOOL OUT' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../../../.." && pwd -P)
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
mkdir -p "$2"
out=$(cd "$2" && pwd -P)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT HUP TERM
mkdir -p "$work/src/modules" "$work/src/check" "$work/product"
lib="$root/lmx-dev/libraries"
base="$root/docs/com.mtk.map"
v="$root/third_party/lmx_c99_compact/vendor/cjson"
cp "$here/probe.lm2" "$lib/check/pty/files.lm2" "$work/src/modules/"
# Embed the same UTF-8 cases in every product, never read test data from cwd.
{
    printf '%s\n' 'ProbeData:' '    example:' '        n :int' '        return: @char' '        get:'
    i=0
    while IFS= read -r line; do
        i=$((i+1))
        echo "            if: n = $i"
        printf '%s\n' "$line" | sed -e 's/\\/\\134/g; s/"/\\042/g; s/{/\\173/g; s/}/\\175/g' -e 's/^/                return: "/; s/$/"/'
    done < "$here/documents.jsonl"
    echo '            return: 0'
} > "$work/src/modules/examples.lm2"
cp "$lib/check/check.lm2" "$work/src/check/"
sed 's/^    packages: modules$/& check/' "$base/validation/native/recipe.lm2" > "$work/recipe.lm2"
printf '%s\n' 'KitProbe.start\run()' > "$work/program.lm2"
"$tool" "$work/recipe.lm2" "$work/src" "$work/program.lm2" "$work/product"
. "$root/tools/lmx_dev/target_row.sh"
. "$root/tools/lmx_dev/packages.sh"
host=$(packages_machine)
target=${TARGET:-$host}
row=$(dirname "$tool")/lmx.build
suffix=
set --
case "$target" in
    linux) set -- -lutil ;;
    mac) CC=${CC:-clang}; set -- -D_DARWIN_C_SOURCE ;;
    win)
        suffix=.exe
        if [ "$host" != win ]; then
            grep -q '^win\.switches=' "$row" || exit 2
            sed -n 's/^win\./default./p' "$row" > "$work/cross.build"
            row="$work/cross.build"
            CC=${CC:-x86_64-win32-tcc}
        fi
        # Use Commander's original ConPTY, pipe and job handling. The probe
        # always supplies a separate environment for each child.
        sed -e '/^#ifdef NC_OWNER_TERMINAL$/,/^#endif$/d' \
            -e 's/env = nc_win_environment(kind);/env = sc_environment();/' \
            "$base/lmx_commander/native/win/port_sessions.h" > "$work/sessions.h" ;;
    *) exit 2 ;;
esac
lmx_target "$row" "${ATOMIC:-}"
if [ "${LMX_NO_AUDIO:-0}" = 1 ]; then CFLAGS="$CFLAGS -DSC_NO_AUDIO"; fi
"${CC:-tcc}" $CFLAGS -std=c99 -I"$here" -I"$work" -I"$v" -I"$lib/process" \
    -o "$work/lmx$suffix" "$work/product/lmx.c" "$v/cJSON.c" "$@" $LIBS
mv "$work/lmx$suffix" "$out/lmx$suffix"
mv "$work/product/lmx.lmx" "$out/lmx.lmx"
