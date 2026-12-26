#!/bin/sh
# From a macOS terminal, give a native Tool and a fresh output folder.
set -eu
[ "$#" = 2 ] || [ "$#" = 3 ] || { echo 'Usage: sh kit/check_macos.sh TOOL OUT [SDL_RUNTIME]' >&2; exit 2; }
[ "$(uname -s)" = Darwin ] || { echo 'Run this check on macOS.' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
network=$(cd "$here/.." && pwd -P)
python=${PYTHON:-python3}
export TARGET=mac CC=${CC:-clang}
sh "$here/build.sh" "$@"
kit=$(cd "$2" && pwd -P)
tree="$kit/tree/lmx"
"$python" -B "$here/check_documents.py" "$kit"
"$python" -B "$here/check_keyboard.py" "$kit"
"$python" -B "$here/check.py" "$kit"
if [ "$#" = 3 ]; then
    if [ "${MIX_SHOW_WINDOW:-0}" = 1 ]; then
        "$python" -B "$here/check_window.py" "$kit/window" --open
    else
        "$python" -B "$here/check_window.py" "$kit/window"
    fi
fi
sh "$network/checks/run.sh" "$1" "$(mktemp -d)/check" "$tree" text
for test in documents images; do
    "$python" -B "$network/check_collaboration_$test.py" "$tree"
done
if [ "${MIX_CHECK_SDK:-0}" = 1 ]; then
    "$python" -B "$network/mcp/check_sdk.py" "$tree"
fi
echo "PASS Mix kit on $(uname -sm) at $kit"
