#!/bin/sh
# The reference digest comes from GNU coreutils, independently of the tree.
set -eu
[ "$#" -eq 2 ] || { echo 'Usage: sh checks/pins.sh TOOL TREE' >&2; exit 2; }
command -v b2sum >/dev/null || { echo 'Missing b2sum from GNU coreutils' >&2; exit 2; }
tool=$(realpath "$1")
tree=$(realpath "$2")
here=$(cd "$(dirname "$0")" && pwd -P)
cd "$here/../../../../.."
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT HUP TERM
lib=lmx-dev/libraries
p=$lib/check/pty
sh "$p/build.sh" "$tool" "$work/test" 'PinCheck.start\run()' "$here/pins.lm2" \
    "$here/session.lm2" "$lib/process/live/live.lm2" "$p/transcript.lm2" "$p/terminal_set.lm2"
CHECK_WORK="$work" CHECK_EXE="$tree" "$work/test/product/lmx"
