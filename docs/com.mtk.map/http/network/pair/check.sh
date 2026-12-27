#!/bin/sh
# Run from the repository root. A second executable pair enables the WWM round trip.
set -eu
[ "$#" = 2 ] || [ "$#" = 4 ] || { echo 'sh check.sh TOOL MIX_PAIR [TREE CLIENT]' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
lib=lmx-dev/libraries
p=$lib/check/pty
sh "$p/build.sh" "$1" "$work/check" 'PairCheck.start\run()' \
    "$here/check.lm2" "$here/meeting.lm2" "$here/../checks/session.lm2" \
    "$lib/process/live/live.lm2" "$p/terminal_set.lm2" "$p/loopback.lm2" "$p/transcript.lm2"
unset CHECK_EXE CHECK_CLIENT
if [ "$#" = 4 ]; then
    CHECK_EXE=$(realpath "$3")
    CHECK_CLIENT=$(realpath "$4")
    export CHECK_EXE CHECK_CLIENT
fi
CHECK_PAIR=$(realpath "$2") CHECK_WORK="$work" "$work/check/product/lmx" < "$here/cases.jsonl"
echo 'PASS paired consoles, refusals, exact repeat and protected channel'
