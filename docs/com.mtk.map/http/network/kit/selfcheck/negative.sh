#!/bin/sh
# Developer test only. Work on a private copy, never on the supplied kit.
set -eu
[ "$#" = 2 ] || { echo 'usage: sh selfcheck/negative.sh TOOL KIT' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../../../.." && pwd -P)
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
kit=$(cd "$2" && pwd -P)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT HUP TERM
work=$(cd "$work" && pwd -P)
cd "$root"
sh lmx-dev/libraries/check/build.sh "$tool" "$work/driver" 'KitFailures.start\run()' "$here/negative.lm2"
cp -R "$kit" "$work/Kit with spaces"
mkdir "$work/empty"
cd "$work/empty"
unset CHECK_ATOMIC CHECK_WINDOW
if [ -d "$kit/window" ]; then export CHECK_WINDOW=1; fi
if [ "$(uname -s)" = Linux ]; then
    needed=$(readelf -Wd "$kit/client/lmx")
    case "$needed" in *"[libatomic.so.1]"*) export CHECK_ATOMIC=1 ;; esac
fi
CHECK_MIX="$work/Kit with spaces/lmx" "$work/driver/product/lmx"
