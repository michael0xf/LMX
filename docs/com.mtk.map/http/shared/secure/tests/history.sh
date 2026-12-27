#!/bin/sh
set -eu
[ "$#" -eq 3 ] || { echo 'history.sh TOOL NEW_DIRECTORY APP' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
sh lmx-dev/libraries/check/build.sh "$1" "$2" 'SecureHistory.start\run()' \
    "$here/cluster.lm2" "$here/history.lm2" >&2
exe=$(cd "$2/product" && pwd)/lmx
app=$(cd "$(dirname "$3")" && pwd)/$(basename "$3")
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
(cd "$work" && CHECK_APP=$app "$exe" < "$here/history.jsonl")
