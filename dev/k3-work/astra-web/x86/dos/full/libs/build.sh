#!/bin/sh
set -eu
[ "$#" = 1 ] || { echo "usage: build.sh OUT_DIR" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
exec sh "$here/../../../../../../../lmx-dev/libraries/commander/build.sh" "$here/adapter.sh" "$1"
