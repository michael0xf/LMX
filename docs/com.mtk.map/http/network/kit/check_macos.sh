#!/bin/sh
# From a macOS terminal, give a native Tool and a fresh output folder.
set -eu
. "$(dirname "$0")/../../../lmx_commander/native/build_options.sh"
[ "$#" = 2 ] || [ "$#" = 3 ] || { echo 'Usage: sh kit/check_macos.sh [--no-graphics] [--no-audio] TOOL OUT [SDL_RUNTIME]' >&2; exit 2; }
if [ "${LMX_NO_GRAPHICS:-0}" = 1 ]; then set -- "$1" "$2"; fi
[ "$(uname -s)" = Darwin ] || { echo 'Run this check on macOS.' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
network=$(cd "$here/.." && pwd -P)
python=${PYTHON:-python3}
export TARGET=mac CC=${CC:-clang}
sh "$here/build.sh" -- "$@"
kit=$(cd "$2" && pwd -P)
tree="$kit/tree/lmx"
tool=$(realpath "$1")
(cd "$network/../../../.." && sh "$here/check.sh" "$tool" "$kit" documents keyboard files)
if [ "$#" = 3 ]; then
    if [ "${MIX_SHOW_WINDOW:-0}" = 1 ]; then
        "$python" -B "$here/check_window.py" "$kit/window" --open
    else
        "$python" -B "$here/check_window.py" "$kit/window"
    fi
fi
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT HUP TERM
(cd "$network/../../../.." && sh "$network/checks/run.sh" "$tool" "$work/check" "$tree" text documents images)
if [ "${MIX_CHECK_SDK:-0}" = 1 ]; then
    "$python" -B "$network/mcp/check_sdk.py" "$tree"
fi
echo "PASS Mix kit on $(uname -sm) at $kit"
