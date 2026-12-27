#!/bin/sh
# Visit six real services through their agents, HTTP clients and Commander.
set -eu
[ "$#" -eq 2 ] || { echo 'Usage: sh checks/network.sh TOOL MIX_BUILD' >&2; exit 2; }
tool=$(realpath "$1")
build=$(realpath "$2")
here=$(cd "$(dirname "$0")" && pwd -P)
cd "$here/../../../../.."
lib=lmx-dev/libraries
apps=docs/com.mtk.map
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
trap 'exit 1' INT TERM HUP
sh "$lib/check/pty/build.sh" "$tool" "$out/driver" 'NetworkCheck.start\run()' \
    "$lib/check/pty/loopback.lm2" "$lib/check/pty/terminal_set.lm2" \
    "$lib/process/live/live.lm2" "$lib/door/json/values.lm2" "$here/mix_session.lm2" \
    "$apps/lmx_commander/native/tests/panels.lm2" "$apps/http/shared/secure/tests/cluster.lm2" "$here/network/"*.lm2
mkdir "$out/work"
CHECK_WORK="$out/work" CHECK_APP="$build/tree/product/lmx" CHECK_CLIENT="$build/client/lmx" \
    CHECK_EXE="$build/commander/lmx_commander" CHECK_BUILD="$build" \
    "$out/driver/product/lmx" < "$here/network/network.jsonl"
