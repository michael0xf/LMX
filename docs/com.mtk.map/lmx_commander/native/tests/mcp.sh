#!/bin/sh
# From the checkout root. The catalogue sits next to the Commander executable.
set -eu
[ "$#" = 2 ] || { [ "$#" = 3 ] && [ "$3" = --sdl ]; } || { echo 'sh mcp.sh TOOL COMMANDER [--sdl]' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
lib=lmx-dev/libraries
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
sh "$lib/check/pty/build.sh" "$1" "$work/check" 'CommanderMcp.start\run()' \
    "$here/mcp.lm2" "$here/panels.lm2" "$lib/check/pty/sdl.lm2" "$lib/check/pty/loopback.lm2" \
    "$lib/check/mcp/mcp_probe.lm2" "$lib/process/live/live.lm2"
unset CHECK_SDL
if [ "$#" = 3 ]; then export CHECK_SDL=1; fi
CHECK_EXE="$(realpath "$2")" CHECK_WORK="$work" "$work/check/product/lmx" < "$here/mcp.jsonl"
echo 'PASS Commander MCP, actions, catalogue and keyboard confirmation'
