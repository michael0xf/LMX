#!/bin/sh
# Build Windows clients, the WWM owner, orders and stock together.
set -eu
[ "$#" = 2 ] || { [ "$#" = 3 ] && [ "$3" = tree ]; } || { echo 'usage: sh win/owners.sh TOOL NEW_DIRECTORY [tree]' >&2; exit 2; }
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
if [ "$#" = 3 ]; then
    kinds=tree
    BUILD_NETWORK_TEST=0 CC="$compiler" sh "$here/build.sh" "$tool" "$out/client"
else
    kinds="tree orders stock"
    BUILD_NETWORK_TEST=1 CC="$compiler" sh "$here/build.sh" "$tool" "$out/client"
    sh "$lib/service/generator/build.sh" "$tool" "$out/generator"
    generator=$out/generator/product/lmx
    if [ -f "$generator.exe" ]; then generator=$generator.exe; fi
fi
for kind in $kinds; do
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
# the copies of wwm's files and of the programs that name it, in the joined form of this build: no include of a source, `MixWire.x` as one root package
joined() {
    for file in "$@"; do
        sed -E -e '/^include: "[A-Za-z_]*\.lm2"$/d' \
            -e 's/(@?)([a-z_]+)\.(Mix[A-Za-z]*|MapDocumentMessage)\\/\1\3./g' \
            -e 's/@([a-z_]+)\.(Mix[A-Za-z]*|MapDocumentMessage)/@\2/g' \
            "$file" >"$file.joined" && mv "$file.joined" "$file" || exit 2
    done
}
    # in this flat form wwm.lm2 is one module: its roots but MapDocumentMessage stand under the root `wwm` again, the post paths with them
    awk 'done != 1 && seen && /^(import|post|remote|start):/ { print "wwm:"; done = 1 } /^MapDocumentMessage:$/ { seen = 1 } done { print (length($0) ? "    " $0 : $0); next } { print }' "$src/wwm.lm2" |
        sed -e 's/me\\wwm\\MapDocumentMessage/me\\MapDocumentMessage/' -e 's/ wwm\\MapDocumentMessage\\answer/ MapDocumentMessage\\answer/' >"$src/wwm.joined" && mv "$src/wwm.joined" "$src/wwm.lm2" || exit 2
    joined "$src/"*.lm2
    modules=$(cd "$src" && for file in *.lm2; do [ "$file" = program.lm2 ] || echo "$file"; done)
    APPLICATION_ROOT="$src" PROGRAM=program.lm2 MODULES="$modules" \
        TARGET=win WINDOWS_CC="$compiler" CC="sh $here/link.sh" \
        EXTRA_PACKAGES="$extra crypto" APP_PACKAGE=lmx-dev/libraries/wwm \
        sh "$app/app/check/build.sh" "$tool" "$out/$kind"
done
