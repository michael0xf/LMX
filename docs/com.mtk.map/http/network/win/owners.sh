#!/bin/sh
# Build Windows clients, the WWM owner, orders and stock together.
set -eu
[ "$#" = 2 ] || { echo 'usage: sh win/owners.sh TOOL NEW_DIRECTORY' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
network=$here/..
root=$(cd "$network/../../../.." && pwd)
tool=$(realpath "$1")
mkdir "$2"
out=$(cd "$2" && pwd)
cd "$root"
lib=$root/lmx-dev/libraries
app=docs/com.mtk.map/http
case $(uname -s) in
    MINGW*|MSYS*|CYGWIN*) compiler=${CC:-tcc} ;;
    *) compiler=${CC:-x86_64-win32-tcc} ;;
esac
BUILD_NETWORK_TEST=1 CC="$compiler" sh "$here/build.sh" "$tool" "$out/client"
sh "$lib/service/generator/build.sh" "$tool" "$out/generator"
generator=$out/generator/product/lmx
if [ -f "$generator.exe" ]; then generator=$generator.exe; fi
for kind in tree orders stock; do
    src=$out/model-$kind
    mkdir "$src"
    cp "$lib/wwm/"*.lm2 "$src/"
    sh "$network/../../src/native/bind.sh" "$src"
    # Use the same L2 keys and transport as the Windows client. Import
    # WWM's C package rows below but select its platform modules here.
    for part in keys link sodium values; do cp "$out/client/src/modules/$part.lm2" "$src/"; done
    cp "$network/port.lm2" "$network/../address.lm2" "$src/"
    cp "$here/transport.lm2" "$src/peer.lm2"
    sed '/<unistd.h>/d' "$lib/wwm/exchange.lm2" >"$src/exchange.lm2"
    sed 's/c.getenv("LMX_TREE_CHANNEL")/c.lmx_tree_key_path(0)/g' "$network/channel.lm2" >"$src/channel.lm2"
    extra=door
    if [ "$kind" = tree ]; then
        sed -n '/^TreeOwner:/,/^TreeProxy:/ { /^TreeProxy:/!p; }' "$network/tree.lm2" > "$src/tree.lm2"
        cp "$here/owner.lm2" "$network/share/policy.lm2" "$src/"
        cp "$network/../shared/secure/vault.lm2" "$src/"
        sed -e 's/c.getenv("LMX_TREE_CHANNEL")/c.lmx_tree_key_path(0)/g' -e 's/c.getenv("LMX_TREE_JOURNAL_KEYS")/c.mv_env(0)/g' -e 's/c.getenv("LMX_TREE_JOURNAL_DATA")/c.mv_env(1)/g' "$network/journal.lm2" > "$src/journal.lm2"
        printf '%s\n' 'WindowsTree.start\run()' > "$src/program.lm2"
    else
        extra="door db service"
        case $kind in
            orders) cp "$app/orders/service.lmx" "$src/service.lmx" ;;
            stock) cp "$lib/service/tests/stock.lmx" "$src/service.lmx" ;;
        esac
        (cd "$src" && "$generator" > generated.lm2)
        cp "$network/business/$kind.lm2" "$network/business/owner.lm2" "$network/business/program.lm2" "$src/"
    fi
    modules=$(cd "$src" && for file in *.lm2; do [ "$file" = program.lm2 ] || echo "$file"; done)
    APPLICATION_ROOT="$src" PROGRAM=program.lm2 MODULES="$modules" \
        TARGET=win WINDOWS_CC="$compiler" CC="sh $here/link.sh" \
        EXTRA_PACKAGES="$extra crypto" APP_PACKAGE=lmx-dev/libraries/wwm \
        sh "$app/app/check/build.sh" "$tool" "$out/$kind"
done
