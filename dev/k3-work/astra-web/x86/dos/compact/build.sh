#!/bin/sh
# Reuse Commander's 386 ABI, HTTPS stack and static archives. Link only the
# members needed by the official LMX Compact entry point.
set -eu
[ "$#" = 3 ] || { echo "usage: build.sh HOST_LMX DEPS_DIR OUTPUT" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
dos=$(cd "$here/.." && pwd)
root=$(cd "$dos/../../../../.." && pwd)
tool=$(realpath "$1")
deps=$(cd "$2" && pwd)
mkdir -p "$3/bin"
out=$(cd "$3" && pwd)
lib=$root/lmx-dev/libraries
install=$lib/install
cc=${DOS_CC:-i586-pc-msdosdjgpp-gcc}
ulimit -s 65536
cd "$root"
mkdir -p "$out/src/modules" "$out/product"
for pkg in crypto install; do
    mkdir -p "$out/src/$pkg"
    cp "$lib/$pkg/"*.lm2 "$out/src/$pkg/"
done
# Always use the repository's signed release list and publisher key.
if [ "$(cat "$install/modules.v2.pub")" = 7e5b3fe7bde5a95d2900c316c40497a5b1a1be0325268bb8818bd366aa323e81 ]; then
    echo "Refusing the test catalogue key." >&2
    exit 2
fi
sh "$install/embed.sh" "$out/install_list.h" "$install/modules.v2.lmx" "$install/modules.v2.pub"
sh tools/lmx_dev/about.sh "$out/lmx_about.h"
cat "$install/compact/start.lm2" >>"$out/src/install/install.lm2"
python3 "$here/stage.py" "$install" "$out"
printf '%s\n' 'recipe:' '    start: full' '    packages: modules crypto install' '    product: "lmx.c"' '    targets:' '        dos:' '            switches: "-march=i386"' '            libraries: ""' '    checks:' > "$out/recipe.lm2"
printf '%s\n' 'install.standalone\run()' >"$out/program.lm2"
"$tool" "$out/recipe.lm2" "$out/src" "$out/program.lm2" "$out/product"
sh "$install/compact/graph.sh" "$out/product/lmx" "$out/embedded.c"
compile() {
    "$cc" -std=gnu99 -march=i386 -Os -fno-strict-aliasing -Werror \
        -I"$dos/threads" -I"$dos" -I"$out" "$@"
}
compile -I"$deps/net" $(cat "$deps/data/cflags" "$deps/libs/cflags" "$deps/net/cflags") \
    -I"$install" -DLMX_INSTALL_STANDALONE -Dmain=lmx_loader_main \
    -include "$dos/platform.h" -include "$dos/full/fs.h" -include "$here/port.h" \
    -fsanitize-coverage=trace-pc -c "$out/embedded.c" -o "$out/loader.o"
compile -c "$dos/threads/threads.c" -o "$out/threads.o"
compile -c "$here/main.c" -o "$out/main.o"
sh "$here/link.sh" "$deps" "$out" "$out/bin/LMX.EXE" "$out/main.o"
sh "$here/abi.sh" "$tool" "$deps" "$out"
