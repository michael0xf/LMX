#!/bin/sh
# From the project root: sh lmx-dev/libraries/install/build.sh TOOL NEW_DIRECTORY
set -eu
[ "$#" -ge 2 ] && [ "$#" -le 3 ] || exit 2
mode=${3:-fixture}
case "$mode" in fixture|test-host|loader|sdk) ;; *) exit 2 ;; esac
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
lib=$PWD/lmx-dev/libraries
here=$lib/install
mkdir "$2"
out=$(cd "$2" && pwd -P)
case $(uname -s) in
    Darwin) host=mac; cc=clang ;;
    Linux) host=linux; cc=tcc ;;
    MSYS*|CYGWIN*|MINGW*) host=win; cc=tcc ;;
    *) exit 2 ;;
esac
target=${TARGET:-$host}
if [ "$target" != "$host" ]; then
    [ "$target" = win ] || exit 2
    cc=x86_64-win32-tcc
fi
if [ "$mode" = sdk ]; then
    cc=gcc
    if [ "$target" != "$host" ]; then cc=x86_64-w64-mingw32-gcc; fi
fi
if [ "$mode" = sdk ] && [ "$target" != win ]; then
    export LMX_INSTALL_CC=${CC:-$cc}
    cc=$here/compact/pic.sh
else
    cc=${CC:-$cc}
fi
mkdir -p "$out/src/modules" "$out/product"
for pkg in crypto install; do
    mkdir "$out/src/$pkg"
    cp "$lib/$pkg/"*.lm2 "$out/src/$pkg/"
done
sh "$here/embed.sh" "$out/install_list.h" "${INSTALL_LIST:-$here/modules.lmx}" "${INSTALL_PUB:-$here/modules.pub}"
CC="$cc" TARGET="$target" sh "$here/https/build.sh" "$out/https"
# The CLI fixture only needs the installer. Published Commander builds stay full.
start=${LMX_INSTALL_TEST_START:-full}
case "$mode" in
    loader) start=compact ;;
    sdk) start=full ;;
esac
case "$start" in full|compact) ;; *) exit 2 ;; esac
printf '%s\n' 'recipe:' "    start: $start" '    packages: modules crypto install' '    product: "lmx.c"' '    checks:' > "$out/recipe.lm2"
if [ "$mode" = loader ] || [ "$mode" = sdk ]; then
    sh tools/lmx_dev/about.sh "$out/lmx_about.h"
    cat "$here/compact/start.lm2" >>"$out/src/install/install.lm2"
    if [ "$mode" = sdk ]; then
        cat "$here/compact/sdk.lm2" "$lib/api/table.lm2" >>"$out/src/install/install.lm2"
        printf '%s\n' 'install.hostRequest\serve()' > "$out/program.lm2"
    else
        printf '%s\n' 'install.standalone\run()' > "$out/program.lm2"
    fi
elif [ "$mode" = test-host ]; then
    cp "$here/tests/embedded.lm2" "$out/src/modules/"
    printf '%s\n' 'Host.start\run()' >"$out/program.lm2"
else
    printf '%s\n' 'install.entry\run()' > "$out/program.lm2"
fi
"$tool" "$out/recipe.lm2" "$out/src" "$out/program.lm2" "$out/product"
. tools/lmx_dev/target_row.sh
. tools/lmx_dev/packages.sh
LMX_LIBRARIES=$PWD/third_party/lmx_c99_compact/vendor
packages_machine() { printf '%s' "$target"; }
row=$tool.build
if [ "$target" != "$host" ]; then
    sed -n 's/^win\./default./p' "$row" >"$out/win.build"
    row=$out/win.build
fi
lmx_target "$row" "${ATOMIC:-}"
: >"$out/rows"
for pkg in crypto install; do packages_write "$lib/$pkg" "$pkg" "$out/rows" || exit 2; done
packages_apply "$out/rows"
vf=
for flag in $CFLAGS; do [ "$flag" = -Werror ] || vf="$vf $flag"; done
[ "$target" != mac ] || vf="$vf -D_DARWIN_C_SOURCE"
suffix=
[ "$target" != win ] || suffix=.exe
mz=$LMX_LIBRARIES/miniz
unit=$out/product/lmx.c
binary=$out/product/lmx$suffix
set --
if [ "$mode" = loader ] || [ "$mode" = sdk ]; then
    sh "$here/compact/graph.sh" "$out/product/lmx" "$out/embedded.c"
    unit=$out/embedded.c
    binary=$out/product/lmx-loader$suffix
fi
if [ "$mode" = sdk ]; then
    sh "$lib/api/kernel.sh" "$out/product/lmx.c" "$out/lmx_kernel_api.h"
    unit=$here/compact/host.c
    . "$here/compact/sdk.sh"
fi
"$cc" $vf -std=c99 -I"$out" -I"$out/https" -I"$mz" -DMINIZ_NO_DEFLATE_APIS \
    -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES \
    "$unit" $LMX_CSOURCES "$mz/miniz.c" "$mz/miniz_tinfl.c" "$mz/miniz_zip.c" \
    -o "$binary" "$@" $(cat "$out/https/libs") $LIBS
if [ "$mode" = sdk ]; then sdk_check; fi
