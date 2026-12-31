#!/bin/bash
# One ABI 1 DLL for both nt32 launchers. Stage the common embedded kernel,
# loader, data and message APIs, without Commander modules or a UI host.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../../.." && pwd)
lib=$root/lmx-dev/libraries
install=$lib/install
full=$here/../full
tool=$(realpath "$1")
dir=$(cd "$2/work" && pwd)
mkdir -p "$3"
out=$(cd "$3" && pwd)
cd "$root"
ulimit -s 65536
mkdir -p "$out/src/modules" "$out/product"
for name in door mcp db crypto install; do
    mkdir -p "$out/src/$name"
    cp "$lib/$name/"*.lm2 "$out/src/$name/"
done
cat "$install/compact/start.lm2" "$install/compact/sdk.lm2" "$lib/api/table.lm2" >>"$out/src/install/install.lm2"
sh "$lib/api/stage.sh" "$out"
sed -i '/^    checks:/d' "$out/src/recipe.lm2"
sed '/^        dos:/,$d' "$here/../../targets.lm2" >> "$out/src/recipe.lm2"
echo '    checks:' >> "$out/src/recipe.lm2"
"$tool" "$out/src/recipe.lm2" "$out/src" "$out/src/program.lm2" "$out/product"
LMX_SDK_TOOL="$tool" sh "$lib/api/catalogue/embed.sh" "$out/product/lmx.rows" "$out/lmx_mcp_catalogue.h"
sh "$install/compact/graph.sh" "$out/product/lmx" "$out/graph.c"
sh "$lib/api/kernel.sh" "$out/product/lmx.c" "$out/lmx_kernel_api.h"
sh "$lib/api/session.sh" "$out/graph.c"
python3 -B "$here/../adapt.py" "$out/graph.c" "$out/embedded.c"
bash "$here/link.sh" "$dir" "$out"
