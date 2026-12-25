#!/bin/sh
# The application and its direct check compile the same library sources.
set -eu
src=$(cd "$(dirname "$0")/.." && pwd)
cp "$src/native/pages.lm2" "$1/"
awk -f "$src/native/bind.awk" "$src/contracts.lmx" "$src/collections.lmx" \
    "$src/storage.lmx" "$src/cursor.lmx" "$src/concurrency.lmx" > "$1/map_port.lm2"
