#!/bin/sh
# From the project root: sh lmx-dev/libraries/install/build.sh TOOL NEW_DIRECTORY
set -eu
[ "$#" -ge 2 ] && [ "$#" -le 3 ] || exit 2
mode=${3:-fixture}
shared=0
unset LMX_COMPACT_SDK
case "$mode" in
    fixture|test-host|loader) ;;
    sdk) shared=1 ;;
    compact-sdk) shared=1; export LMX_COMPACT_SDK=1 LMX_CHAT=0 ;;
    *) exit 2 ;;
esac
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
if [ "$shared" = 1 ]; then
    cc=gcc
    if [ "$target" != "$host" ]; then cc=x86_64-w64-mingw32-gcc; fi
fi
static_loader=0
if [ "$mode:$target:$(uname -m)" = loader:linux:x86_64 ]; then
    static_loader=1
    cc=${MUSL_CC:-musl-gcc}
fi
if [ "$shared" = 1 ] && [ "$target" != win ]; then
    export LMX_INSTALL_CC=${CC:-$cc}
    cc=$here/compact/pic.sh
else
    cc=${CC:-$cc}
fi
if [ "$static_loader" = 1 ]; then
    # Check the target headers, including when CC is a release wrapper.
    "$cc" -std=c99 -E -x c - >/dev/null <<'CHECK_MUSL'
#include <features.h>
#if defined(__GLIBC__) || !defined(__linux__) || !defined(__x86_64__)
#error LMX Compact for Linux x86-64 requires a musl compiler (musl-gcc).
#endif
CHECK_MUSL
fi
mkdir -p "$out/src/modules" "$out/product"
pkgs="crypto install"
if [ "$mode" = sdk ]; then pkgs="door mcp db crypto install"; fi
for pkg in $pkgs; do
    mkdir "$out/src/$pkg"
    cp "$lib/$pkg/"*.lm2 "$out/src/$pkg/"
done
sh "$here/embed.sh" "$out/install_list.h" "${INSTALL_LIST:-$here/modules.v2.lmx}" "${INSTALL_PUB:-$here/modules.v2.pub}"
CC="$cc" TARGET="$target" sh "$here/https/build.sh" "$out/https"
# The CLI fixture only needs the installer. Published Commander builds stay full.
start=${LMX_INSTALL_TEST_START:-full}
case "$mode" in
    # The compact distribution limits linked packages, not the kernel graph.
    loader|sdk|compact-sdk) start=full ;;
esac
case "$start" in full|compact) ;; *) exit 2 ;; esac
printf '%s\n' 'recipe:' "    start: $start" '    packages: modules crypto install' '    product: "lmx.c"' '    checks:' > "$out/recipe.lm2"
if [ "$mode" = loader ] || [ "$shared" = 1 ]; then
    sh tools/lmx_dev/about.sh "$out/lmx_about.h"
    cat "$here/compact/start.lm2" >>"$out/src/install/install.lm2"
    if [ "$shared" = 1 ]; then
        cat "$here/compact/sdk.lm2" "$lib/api/table.lm2" >>"$out/src/install/install.lm2"
        if [ "$mode" = compact-sdk ]; then
            printf '%s\n' 'install.hostRequest\serve()' > "$out/program.lm2"
        else
            sh "$lib/api/stage.sh" "$out"
        fi
    else
        printf '%s\n' 'install.standalone\run()' > "$out/program.lm2"
    fi
elif [ "$mode" = test-host ]; then
    cp "$here/tests/embedded.lm2" "$out/src/modules/"
    printf '%s\n' 'Host.start\run()' >"$out/program.lm2"
else
    printf '%s\n' 'install.entry\run()' > "$out/program.lm2"
fi
if [ "$mode" = sdk ]; then
    "$tool" "$out/src/recipe.lm2" "$out/src" "$out/src/program.lm2" "$out/product"
    LMX_SDK_TOOL="$tool" sh "$lib/api/catalogue/embed.sh" "$out/product/lmx.rows" "$out/lmx_mcp_catalogue.h"
else
    "$tool" "$out/recipe.lm2" "$out/src" "$out/program.lm2" "$out/product"
fi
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
for pkg in $pkgs; do packages_write "$lib/$pkg" "$pkg" "$out/rows" || exit 2; done
if [ "$mode" = sdk ]; then
    # cJSON keeps the last parse error even on successful calls. Isolate
    # this scratch location for simultaneous callers without editing vendor files.
    awk '/^static error global_error =/ { sub(/^static /,"static __thread "); n++ }
         { print } END { if (n != 1) exit 2 }' "$LMX_LIBRARIES/cjson/cJSON.c" >"$out/cJSON.c"
    printf 'include\t%s\nsource\t%s\n' "$LMX_LIBRARIES/cjson" "$out/cJSON.c" >>"$out/rows"
fi
packages_apply "$out/rows"
vf=-DLMX_INSTALL_STANDALONE
for flag in $CFLAGS; do [ "$flag" = -Werror ] || vf="$vf $flag"; done
if [ "$static_loader" = 1 ]; then
    vf="$vf -static -Os -ffunction-sections -fdata-sections -Wl,--gc-sections -s"
fi
[ "$target" != mac ] || vf="$vf -D_DARWIN_C_SOURCE"
suffix=
[ "$target" != win ] || suffix=.exe
mz=$LMX_LIBRARIES/miniz
unit=$out/product/lmx.c
binary=$out/product/lmx$suffix
set --
if [ "$mode" = loader ] || [ "$shared" = 1 ]; then
    sh "$here/compact/graph.sh" "$out/product/lmx" "$out/embedded.c"
    unit=$out/embedded.c
fi
if { [ "$mode" = loader ] || [ "$shared" = 1 ]; } && [ "$target" = win ] && "$cc" -dM -E -x c - </dev/null 2>/dev/null | grep -q '^#define __MINGW64__ '; then
    # The generated Windows unit includes windows.h before the libcurl port.
    vf="$vf -DMICROSOFT_WINDOWS_WINBASE_H_DEFINE_INTERLOCKED_CPLUSPLUS_OVERLOADS=0 -include winsock2.h -Wl,--no-insert-timestamp"
    # The package row also supports TinyCC's advapi32.lib.def.
    LIBS=$(printf '%s\n' "$LIBS" | sed 's/-ladvapi32[.]lib/-ladvapi32/g')
fi
if [ "$shared" = 1 ]; then
    sh "$lib/api/kernel.sh" "$out/product/lmx.c" "$out/lmx_kernel_api.h"
    sh "$lib/api/session.sh" "$out/embedded.c"
    unit=$here/compact/host.c
    . "$here/compact/sdk.sh"
fi
"$cc" $vf -std=c99 -I"$out" -I"$out/https" -I"$mz" -DMINIZ_NO_DEFLATE_APIS \
    -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES \
    "$unit" $LMX_CSOURCES "$mz/miniz.c" "$mz/miniz_tinfl.c" "$mz/miniz_zip.c" \
    -o "$binary" "$@" $(cat "$out/https/libs") $LIBS
if [ "$shared" = 1 ]; then sdk_check; fi
