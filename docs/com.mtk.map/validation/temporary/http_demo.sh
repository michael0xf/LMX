#!/bin/sh
set -eu
[ "$#" -eq 3 ] || { echo 'http_demo.sh TOOL NEW_DIRECTORY BUILD' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
pty=$PWD/lmx-dev/libraries/check/pty
C_INCLUDE_PATH=$pty sh lmx-dev/libraries/check/build.sh "$1" "$2" 'Demo.start\run()' \
    "$pty/loopback.lm2" "$here/../host.lm2" "$here/../rewrite.lm2" "$here/http_app.lm2" \
    "$here/demo_reader.lm2" "$here/demo_http.lm2" "$here/http_demo.lm2" >&2
CHECK_EXE=$(realpath "$2/product/lmx")
CHECK_ENGINE=$(realpath "$3/engine/lmx")
export CHECK_EXE CHECK_ENGINE
unset DEMO_RETURN
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
cp "$here/http_demo.json" "$here/../../http/request.lmx" "$here/../../http/reply.lmx" \
    "$here/../../http/failure.lmx" "$work/"
cd "$work"
"$CHECK_EXE"
