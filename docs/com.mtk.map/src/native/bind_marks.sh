#!/bin/sh
# Extend the same native page layout that bind.sh just copied to OUT.
set -eu
[ "$#" = 2 ] || { echo 'usage: sh bind_marks.sh TOOL OUT' >&2; exit 2; }
tool=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
export MAP_BIND_OUT
MAP_BIND_OUT=$(cd "$2" && pwd)
src=$(cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
cd "$src/../../.."
sh lmx-dev/libraries/check/build.sh "$tool" "$work/bind" 'MapBinding.start\run()' \
    "$src/native/bind_marks.lm2" "$src/../validation/host.lm2" "$src/../validation/rewrite.lm2" >&2
cd "$src"
"$work/bind/product/lmx"
