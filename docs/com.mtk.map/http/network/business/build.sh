#!/bin/sh
# Build both owners from the same descriptions as the standalone services.
set -eu
[ "$#" = 2 ] || { echo "usage: sh build.sh TOOL NEW_DIRECTORY" >&2; exit 2; }
tool=$(realpath "$1")
here=$(cd "$(dirname "$0")" && pwd)
mkdir "$2"
out=$(cd "$2" && pwd)
cd "$here/../../../../.."
service=lmx-dev/libraries/service
app=docs/com.mtk.map/http
secure=$app/shared/secure
generator=$out/generator/product/lmx
sh "$service/generator/build.sh" "$tool" "$out/generator"
compiler=${CC:-tcc}
for kind in orders stock; do
    src=$out/model-$kind
    mkdir "$src"
    case $kind in
        orders) cp "$app/orders/service.lmx" "$src/service.lmx" ;;
        stock) cp "$service/tests/stock.lmx" "$src/service.lmx" ;;
    esac
    (cd "$src" && "$generator" > generated.lm2)
    cp "$here/$kind.lm2" "$here/owner.lm2" "$here/program.lm2" "$here/../port.lm2" \
        "$here/../channel.lm2" "$secure/keys.lm2" "$secure/link.lm2" "$app/../rights/sodium.lm2" \
        "$app/address.lm2" lmx-dev/libraries/door/json/values.lm2 "$src/"
    APPLICATION_ROOT="$src" PROGRAM=program.lm2 \
        MODULES="$kind.lm2 owner.lm2 port.lm2 generated.lm2 address.lm2 values.lm2 channel.lm2 keys.lm2 link.lm2 sodium.lm2" \
        BUSINESS_CC="$compiler" CC="sh $here/link.sh" \
        EXTRA_PACKAGES="door db service wwm" APP_PACKAGE="$app/network" \
        sh "$app/app/check/build.sh" "$tool" "$out/$kind"
done
