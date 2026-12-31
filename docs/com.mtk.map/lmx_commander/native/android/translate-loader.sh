#!/bin/sh
# Translate the compact loader the same way as install/build.sh loader mode.
set -eu
[ "$#" = 1 ] || { echo "usage: TOOL=... sh translate-loader.sh OUT" >&2; exit 2; }
root=$(cd "$(dirname "$0")/../../../../.." && pwd)
tool=${TOOL:-/home/mtk/k3-tool/lmx}
lib=$root/lmx-dev/libraries
here=$lib/install
out=$1
mkdir -p "$out/src/modules" "$out/product"
for pkg in crypto install; do
    mkdir -p "$out/src/$pkg"
    cp "$lib/$pkg/"*.lm2 "$out/src/$pkg/"
done
sh "$here/embed.sh" "$out/install_list.h" "${INSTALL_LIST:-$here/modules.v2.lmx}" "${INSTALL_PUB:-$here/modules.v2.pub}"
sh "$root/tools/lmx_dev/about.sh" "$out/lmx_about.h"
cat "$here/compact/start.lm2" >>"$out/src/install/install.lm2"
printf '%s\n' 'install.standalone\run()' > "$out/program.lm2"
printf '%s\n' 'recipe:' '    start: full' '    packages: modules crypto install' '    product: "lmx.c"' '    checks:' > "$out/recipe.lm2"
echo "translating compact loader with $tool"
"$tool" "$out/recipe.lm2" "$out/src" "$out/program.lm2" "$out/product"
sh "$here/compact/graph.sh" "$out/product/lmx" "$out/embedded.c"
ls -l "$out/product" "$out/embedded.c"
echo "translated compact loader"
