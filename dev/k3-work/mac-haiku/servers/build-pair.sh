#!/bin/sh
# The two services that a server must keep alive for weeks, built on one product 2 (the tool of a generation): the documentation server
# (the Commander reference, docs/runtime_server/native, GET on its /mcp) and the order service (docs/com.mtk.map/http/orders, GET on its
# /orders/<id>). Each build is a fresh folder; the logs and the exit codes are beside it. Run from the root of the checkout, through the
# memory window (see servers/README.md):
#   sh dev/k3-work/mac-haiku/servers/build-pair.sh <TOOL, the lmx binary of product 2> <OUT folder, not there yet>
set -u
[ "$#" = 2 ] || { echo "usage: sh $0 TOOL_LMX OUT (not there yet)" >&2; exit 2; }
TOOL=$1
OUT=$2
[ -x "$TOOL" ] || { echo "no tool $TOOL" >&2; exit 2; }
[ ! -e "$OUT" ] || { echo "exists: $OUT" >&2; exit 2; }
mkdir -p "$OUT" || exit 2
ABS=$(cd "$OUT" && pwd)
TOOLDIR=$(cd "$(dirname "$TOOL")" && pwd)
TOOLABS="$TOOLDIR/$(basename "$TOOL")"
CC=gcc sh docs/runtime_server/native/build.sh "$TOOLDIR" "$ABS/doc" > "$ABS/doc.build.log" 2>&1
echo "doc exit $?" | tee "$ABS/doc.exit"
CC=gcc BUILD_CATALOGUE=1 sh docs/com.mtk.map/http/orders/build.sh "$TOOLABS" "$ABS/orders" > "$ABS/orders.build.log" 2>&1
echo "orders exit $?" | tee "$ABS/orders.exit"
