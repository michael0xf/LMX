#!/bin/sh
set -eu
here=$(cd "$(dirname "$0")" && pwd)
C_INCLUDE_PATH="$here/.." sh lmx-dev/libraries/check/build.sh "$1" "$2" 'AgentChannel.start\run()' "$here/agent_channel.lm2"
out=$(cd "$2" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
(cd "$work" && env -i CHECK_DRIVER="$out/product/lmx" "$out/product/lmx" < "$here/agent_channel.json")
