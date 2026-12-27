#!/bin/sh
set -eu
[ "$#" -eq 3 ] || { echo 'race.sh TOOL NEW_DIRECTORY APP' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
sh lmx-dev/libraries/check/build.sh "$1" "$2" 'SecureRace.start\run()' \
    "$here/cluster.lm2" "$here/race.lm2" lmx-dev/libraries/check/choices.lm2 >&2
exe=$(cd "$2/product" && pwd)/lmx
app=$(cd "$(dirname "$3")" && pwd)/$(basename "$3")
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
(cd "$work" && CHECK_APP=$app "$exe")
