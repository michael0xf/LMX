#!/bin/sh
# Integration check, same translated LMX as the interactive versions.
set -eu
[ "$#" = 1 ] || { echo 'usage: check.sh DOS_OUTPUT_DIR' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
for display in terminal graphics; do
    dir="$1/test-$display"
    cmp "$dir/lmx.lmx" "$1/$display/lmx.lmx"
    result=$(MEM=${MEM:-32} DOS_RESULT=PANEL.OK sh "$here/threads/boot.sh" lmx "$dir/lmx.exe" "$dir/lmx.lmx") ||
        { printf '%s\n' "$result" >&2; exit 1; }
    printf '%s\n' "$result"
    printf '%s\n' "$result" | grep -q '5 frames Tab Enter Backspace Tab Esc OK'
done
