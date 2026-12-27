#!/bin/sh
set -eu
[ "$#" -eq 2 ] || { echo 'clearshell_probe.sh TOOL NEW_DIRECTORY' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
sh lmx-dev/libraries/check/build.sh "$1" "$2" 'ClearShellProbe.start\run()' \
    "$here/../host.lm2" "$here/clearshell_probe.lm2" >&2
exe=$(cd "$2/product" && pwd)/lmx
export CLEAR_SOURCE="$PWD/dev/mixa_sandbox/lmx_commander/clearshell_reference/ClearShell/app/src/main/java"
export CLEAR_TEMPLATE="$here/FSync.java"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
(cd "$work" && "$exe")
