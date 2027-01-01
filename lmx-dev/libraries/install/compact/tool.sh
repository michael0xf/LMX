#!/bin/sh
# Host Tool, target output folder and an isolated build folder.
set -eu
tool=$1
dest=$2
work=$3
here=$(cd "$(dirname "$0")" && pwd -P)
lib=$PWD/lmx-dev/libraries
mkdir -p "$work/src/modules" "$work/src/check" "$work/product"
printf '%s\n' 'recipe:' '    start: compact' '    packages: modules check' \
    '    product: "lmx.c"' '    checks:' > "$work/recipe.lm2"
printf '%s\n' 'ToolCheck.run\start()' > "$work/program.lm2"
cp "$lib/check/check.lm2" "$work/src/check/"
cp "$lib/check/pty/files.lm2" "$here/tool_check.lm2" "$work/src/modules/"
"$tool" "$work/recipe.lm2" "$work/src" "$work/program.lm2" "$work/product"
sh "$here/graph.sh" "$work/product/lmx" "$work/embedded.c"
cp "$work/product/lmx.lmx" "$dest/check.lmx"

# Translate the self-build command as an ordinary LMX product. Unlike the
# smoke test, it runs from the graph installed beside the executable.
mkdir -p "$work/self/src/modules" "$work/self/src/check" "$work/self/product"
cp "$lib/check/check.lm2" "$work/self/src/check/"
cp "$here/rebuild.lm2" "$work/self/src/modules/"
printf '%s\n' 'Rebuild.run\start()' > "$work/self/program.lm2"
"$tool" "$work/recipe.lm2" "$work/self/src" "$work/self/program.lm2" "$work/self/product"
cp "$work/self/product/lmx.lmx" "$dest/rebuild.lmx"

. tools/lmx_dev/target_row.sh
. tools/lmx_dev/packages.sh
row=$tool.build
suffix=
case "$TARGET" in
    win)
        suffix=.exe
        sed -n 's/^win\./default./p' "$row" > "$work/win.build"
        row=$work/win.build ;;
esac
lmx_target "$row" "${ATOMIC:-}"
if [ "$TARGET" = mac ]; then CFLAGS="$CFLAGS -D_DARWIN_C_SOURCE"; fi
for ext in lmx build c; do cp "$tool.$ext" "$dest/lmx.$ext"; done
sh tools/lmx_dev/about.sh "$work/lmx_about.h"
"$CC" $CFLAGS -std=c99 -I"$work" -I"$dest" tools/lmx_dev/tool_main.c -o "$dest/lmx$suffix" $LIBS

LMX_LIBRARIES=$PWD/third_party/lmx_c99_compact/vendor
packages_machine() { printf '%s' "$TARGET"; }
for pkg in process check; do packages_write "$lib/$pkg" "$pkg" "$work/rows" || exit 2; done
packages_apply "$work/rows" || exit 2
"$CC" $CFLAGS -std=c99 -I"$here" "$work/embedded.c" $LMX_CSOURCES -o "$dest/check$suffix" $LIBS
"$CC" $CFLAGS -std=c99 -I"$here" "$work/self/product/lmx.c" $LMX_CSOURCES -o "$dest/rebuild$suffix" $LIBS
