#!/bin/sh
set -eu
[ "$#" -eq 3 ] || { echo 'http_app.sh TOOL NEW_DIRECTORY APP' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
pty=$PWD/lmx-dev/libraries/check/pty
C_INCLUDE_PATH=$pty sh lmx-dev/libraries/check/build.sh "$1" "$2" 'HttpAppProbe.start\run()' \
    "$pty/loopback.lm2" "$here/../host.lm2" "$here/http_app.lm2" >&2
CHECK_ROWS=$here/http_app.json CHECK_APP=$(realpath "$3") exec "$2/product/lmx"
