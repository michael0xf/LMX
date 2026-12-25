#!/bin/sh
# Run from the checkout root. No writes to the sample or to the user's databases.
set -eu
[ "$#" = 1 ] || { echo "check.sh TOOL" >&2; exit 2; }
service=lmx-dev/libraries/service
orders=docs/com.mtk.map/http/orders
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT HUP TERM
sh "$service/generator/build.sh" "$1" "$work/compiler"
SERVICE_GENERATOR=$work/compiler/product/lmx
export SERVICE_GENERATOR
sh "$service/tests/reject.sh" "$SERVICE_GENERATOR"
BUILD_CATALOGUE=1 sh "$orders/build.sh" "$1" "$work/orders"
# The examples linked from the guide must be exactly what the generator emitted.
cmp "$orders/orders.lm2" "$work/orders/src/modules/generated.lm2"
cmp "$orders/program.lm2" "$work/orders/src/program.lm2"
sh "$orders/check.sh" "$work/orders"
BUILD_CATALOGUE=0 sh "$service/build.sh" "$1" "$service/tests/stock.lmx" "$work/stock"
sh "$service/tests/stock.sh" "$work/stock"
