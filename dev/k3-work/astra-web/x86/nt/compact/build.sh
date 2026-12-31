#!/bin/bash
# Compile the stock Compact graph once. Use the exact i686 crypto, archive,
# transport and runtime objects already built for Commander Full.
set -eu
[ "$#" = 3 ] || { echo 'usage: build.sh HOST_TOOL NT_FULL_DIR OUT_DIR' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
full=$here/../full
root=$(cd "$here/../../../../../.." && pwd -P)
install=$root/lmx-dev/libraries/install
tool=$(realpath "$1")
dir=$(cd "$2/work" && pwd)
mkdir -p "$3"
out=$(cd "$3" && pwd)
cd "$out"
ulimit -s 65536
mkdir -p src/modules product
for name in crypto install; do
    mkdir -p "src/$name"
    cp "$root/lmx-dev/libraries/$name/"*.lm2 "src/$name/"
done
cat "$install/compact/start.lm2" >> src/install/install.lm2
printf '%s\n' 'recipe:' '    start: full' '    packages: modules crypto install' '    product: "lmx.c"' >recipe.lm2
sed '/^        dos:/,$d' "$here/../../targets.lm2" >>recipe.lm2
echo '    checks:' >>recipe.lm2
printf '%s\n' 'install.standalone\run()' >program.lm2
"$tool" "$out/recipe.lm2" "$out/src" "$out/program.lm2" "$out/product"
sh "$install/compact/graph.sh" "$out/product/lmx" "$out/embedded.c"
python3 "$here/../adapt.py" "$out/embedded.c" "$out/nt.c"
. "$dir/params"
cc=$full/cc.sh
"$cc" -std=gnu99 $CFLAGS -include "$full/prefix.h" -include "$here/../../abi.h" \
    -include "$here/../files.h" -DLMX_INSTALL_STANDALONE -Dmain=lmx_loader_main \
    -Os -fno-strict-aliasing -c nt.c -o loader.o
bash "$here/link.sh" "$dir" "$out"
