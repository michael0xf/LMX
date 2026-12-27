#!/bin/sh
# Run from the repository root, with zero or more pairs of target and directory.
set -eu
[ "$#" -ge 1 ] && [ $(( $# % 2 )) = 1 ] || {
    echo 'usage: sh portability/check.sh TOOL [linux|arm64-gnu|win|mac|static KIT] ...' >&2
    exit 2
}
here=$(cd "$(dirname "$0")" && pwd -P)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
sh "$here/build.sh" "$1" "$work/guard"
shift
while [ "$#" -gt 0 ]; do
    sh "$here/inspect.sh" "$work/guard/driver/product/lmx" "$1" "$2"
    shift 2
done
