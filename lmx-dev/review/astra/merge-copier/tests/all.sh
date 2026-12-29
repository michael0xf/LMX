#!/bin/sh
set -eu
here=$(cd "$(dirname "$0")" && pwd)
for f in "$here"/programs/*.lm2; do
    name=$(basename "$f" .lm2)
    export "MERGE_$name=$(cat "$f")
"
done
exec "$1"
