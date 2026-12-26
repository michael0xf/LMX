#!/bin/sh
# The same four modules serve a standalone listener and an existing event loop.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
for source in "$here"/actions.lm2 "$here"/../../door/json/values.lm2 "$here"/../agent/server.lm2 "$here"/../agent/wire.lm2; do
    [ ! -e "$1/$(basename "$source")" ] || { echo "module in use: $source" >&2; exit 2; }
    cp "$source" "$1/"
done
