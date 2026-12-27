#!/bin/sh
# From the checkout root, with either the terminal or SDL Commander.
set -eu
[ "$#" -eq 3 ] || { echo 'demo_collaboration.sh TOOL COMMANDER TREE' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
commander=$(realpath "$2")
tree=$(realpath "$3")
base=$(dirname "$tree")
if [ "$(basename "$base")" = product ]; then base=$(dirname "$base"); fi
client=$tree
if [ "$(basename "$base")" = tree ] && [ -f "$base/../client/lmx" ]; then
    client=$(realpath "$base/../client/lmx")
fi
for exe in "$commander" "$tree" "$client"; do
    [ -x "$exe" ] || { echo "Missing executable: $exe" >&2; exit 1; }
done
work=$(mktemp -d /tmp/mix-XXXXXXXX)
trap 'rm -rf "$work"' EXIT
trap 'exit 0' INT
trap 'exit 1' TERM HUP
lib=lmx-dev/libraries
sh "$lib/check/pty/build.sh" "$1" "$work/runner" 'MixDemo.start\run()' \
    "$here/checks/mix_session.lm2" "$lib/process/live/live.lm2" \
    "$lib/check/mcp/mcp_probe.lm2" "$lib/door/json/values.lm2" \
    "$here/demo/demo.lm2" "$here/demo/editor.lm2" >&2
unset DEMO_OPEN DEMO_WINDOW
if [ -e "$(dirname "$commander")/libSDL3.so.0" ]; then export DEMO_WINDOW=1; fi
export DEMO_COMMANDER="$commander" DEMO_TREE="$tree" DEMO_CLIENT="$client"
export DEMO_WORK="$work" DEMO_RUNNER="$work/runner/product/lmx"
"$DEMO_RUNNER"
