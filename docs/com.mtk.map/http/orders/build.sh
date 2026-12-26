#!/bin/sh
# Run from the checkout root with a compatible Tool and a new output directory.
set -eu
[ "$#" = 2 ] || { echo "build.sh TOOL OUT" >&2; exit 2; }
SERVICE_ACTIONS=docs/com.mtk.map/http/orders/service_actions.lm2
export SERVICE_ACTIONS
exec sh lmx-dev/libraries/service/build.sh "$1" docs/com.mtk.map/http/orders/service.lmx "$2"
