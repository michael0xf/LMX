#!/bin/sh
# One test driver, a fresh terminal and folder for every case.
set -eu
[ "$#" -ge 3 ] || { echo "Usage: sh tests/pty.sh TOOL COMMANDER CASE..." >&2; exit 2; }
tool=$(realpath "$1")
export CHECK_EXE=$(realpath "$2")
shift 2
here=$(cd "$(dirname "$0")" && pwd)
cd "$here/../../../../.."
out=$(mktemp -d)
run=
trap 'rm -rf "$out"; if [ -n "$run" ]; then rm -rf "$run"; fi' EXIT
trap 'exit 1' INT TERM HUP
sh lmx-dev/libraries/check/pty/build.sh "$tool" "$out/driver" 'ViewerCheck.start\run()' \
    "$here/panels.lm2" "$here/viewer.lm2"
for test in "$@"; do
    [ "$test" = viewer ] || { echo "Unknown case $test" >&2; exit 2; }
    echo "PTY $test (LMX)"
    run=$(mktemp -d /tmp/lmx.XXXXXXXX)
    CHECK_WORK="$run" CHECK_CASE="$test" "$out/driver/product/lmx"
    rm -rf "$run"
    run=
done
