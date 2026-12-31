#!/bin/sh
# Full includes a native LMX Tool built from the same component sources.
set -eu
[ "$#" = 3 ] || { echo "usage: guest-tool.sh nt|dos HOST_LMX OUTPUT" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
tool=$(realpath "$2")
mkdir -p "$3/product"
out=$(cd "$3" && pwd)
src=$root/lmx-dev/kernel-3
ulimit -s 65536
{
    printf '%s\n' 'recipe:' '    components: kernel' '    product: "lmx.c"'
    cat "$here/targets.lm2"
    echo '    checks:'
} >"$out/recipe.lm2"
"$tool" "$out/recipe.lm2" "$src" "$src/tool-program.lm2" "$out/product"
case "$1" in
    nt) sh "$here/nt/build.sh" "$out/product/lmx.c" "$out/nt" ;;
    dos) LMX_DOS_TOOL=1 sh "$here/dos/build.sh" "$out/product" "$out/dos" ;;
    *) exit 2 ;;
esac
