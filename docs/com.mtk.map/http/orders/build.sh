#!/bin/sh
# Run from the checkout root with a compatible Tool and a new output directory.
set -eu
[ "$#" = 2 ] || { echo "build.sh TOOL OUT" >&2; exit 2; }
app=docs/com.mtk.map/http
MODULES="$app/orders/orders.lm2" PROGRAM="$app/orders/program.lm2" EXTRA_PACKAGES=db \
    sh "$app/app/check/build.sh" "$1" "$2"
