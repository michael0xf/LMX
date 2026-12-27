#!/bin/sh
# Build once, with a fresh working directory and new identities per test.
set -eu
[ "$#" -ge 3 ] || { echo 'Usage: sh tests/machine.sh TOOL COMMANDER TREE [CASE ...]' >&2; exit 2; }
tool=$(realpath "$1")
commander=$(realpath "$2")
tree=$(realpath "$3")
shift 3
base=$(dirname "$tree")
if [ "$(basename "$base")" = product ]; then base=$(dirname "$base"); fi
client=$tree
if [ "$(basename "$base")" = tree ] && [ -x "$base/../client/lmx" ]; then
    client=$base/../client/lmx
fi
here=$(cd "$(dirname "$0")" && pwd -P)
cd "$here/../../../../.."
lib=lmx-dev/libraries
out=$(mktemp -d)
run=
trap 'rm -rf "$out"; if [ -n "$run" ]; then rm -rf "$run"; fi' EXIT
trap 'exit 1' INT TERM HUP
sh "$lib/check/pty/build.sh" "$tool" "$out/driver" 'MachineChecks.start\run()' \
    "$lib/check/pty/loopback.lm2" "$lib/process/live/live.lm2" \
    docs/com.mtk.map/http/network/checks/session.lm2 "$here/panels.lm2" "$here/machine/"*.lm2
export CHECK_EXE="$tree" CHECK_CLIENT="$client" CHECK_COMMANDER="$commander"
[ "$#" -gt 0 ] || set -- machine roots changed retry restart group group_restart terminal wait wait_copy
for name in "$@"; do
    run=$(mktemp -d /tmp/lmx.XXXXXXXX)
    CHECK_WORK=$(cd "$run" && pwd -P) CHECK_CASE="$name" "$out/driver/product/lmx"
    rm -rf "$run"
    run=
done
