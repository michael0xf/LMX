#!/bin/sh
set -eu
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../../.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
"${ZIG:-zig}" cc -target wasm32-wasi -O1 -D_GNU_SOURCE -Werror=implicit-function-declaration \
    -I"$root/docs/com.mtk.map/lmx_commander/native" -include "$here/commander_fs.h" \
    "$here/check.c" -o "$work/check.wasm"
node --no-warnings "$here/check.mjs" "$work/check.wasm"
