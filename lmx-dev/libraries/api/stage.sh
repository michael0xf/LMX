#!/bin/sh
# Assemble a local application with the same provider contract as /mcp.
set -eu
here=$(cd "$(dirname "$0")" && pwd -P)
lib=$(cd "$here/.." && pwd -P)
src=$1/src
sh "$lib/mcp/actions/stage.sh" "$src/modules"
cp docs/com.mtk.map/http/app/http.lm2 "$here/gateway.lm2" "$src/modules/"
cp "${LMX_EMBEDDED_ACTIONS:-$here/actions.lm2}" "$src/modules/application.lm2"
# As in Commander, the catalogue verifies a single real install source.
{
    cat "$src/install/transport.lm2"
    sed -e '/^include: "transport.lm2"$/d' -e 's/transport\.transport\\fetch/transport\\fetch/g' "$src/install/install.lm2"
} >"$1/install.lm2"
mv "$1/install.lm2" "$src/install/install.lm2"
rm "$src/install/transport.lm2"
printf '%s\n' 'recipe:' '    start: full' '    packages: modules door mcp db crypto install' \
    '    product: "lmx.c"' '    catalogue: "lmx.rows"' '    checks:' >"$src/recipe.lm2"
printf '%s\n' 'Embedded.request\run()' >"$src/program.lm2"
