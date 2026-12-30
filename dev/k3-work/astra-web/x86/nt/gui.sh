#!/bin/sh
set -eu
[ "$#" = 2 ] || { echo 'usage: gui.sh HOST_LMX_TOOL OUT_DIR' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$2"
dir=$(mktemp -d "$2/.gui.XXXXXXXX")
trap 'rm -rf "$dir"' EXIT
trap 'exit 1' INT TERM HUP
sh "$here/../panels/generate.sh" "$1" "$dir"
sh "$here/build.sh" "$dir/lmx.c" "$2"
