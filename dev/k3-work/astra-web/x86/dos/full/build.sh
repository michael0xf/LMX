#!/bin/sh
# Host LMX Tool -> one translated Commander and catalogue -> two DOS displays.
set -eu
[ "$#" = 3 ] || { echo "usage: build.sh HOST_LMX WATT32_TAR_GZ OUT" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
tool=$(realpath "$1")
tarball=$(realpath "$2")
test -x "$tool"
mkdir -p "$3"
out=$(cd "$3" && pwd)
ulimit -s 65536
: "${DJDEV_ZIP:=${DOS_DEPS:-$out/deps}/djdev205.zip}"
export DJDEV_ZIP
test -s "$DJDEV_ZIP" || { echo "Set DJDEV_ZIP to the djdev205.zip distribution for the licence notices." >&2; exit 2; }
# An explicit pre-built dependency path can be reused when iterating on the UI.
deps=${DOS_DEPS:-$out/deps}
if [ -z "${DOS_DEPS:-}" ]; then
    sh "$here/watt.sh" "$tarball" "$deps/watt"
    sh "$here/net/build.sh" "$deps/net" "$deps/watt"
    sh "$here/libs/build.sh" "$deps/libs"
    sh "$here/data/build.sh" "$deps/data"
fi
work=$(mktemp -d "$out/.commander.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
sh "$here/stage.sh" "$work"
sh "$here/assemble.sh" "$work/src/modules"
"$tool" "$work/src/recipe.lm2" "$work/src" "$work/src/program.lm2" "$work/product"
sh "$here/data/catalogue.sh" "$tool" "$work/product" "$work"
sh "$here/link.sh" "$work" "$deps" "$out"
sh "$here/notices.sh" "$deps" "$out/NOTICES.TXT"
sh "$here/../../guest-tool.sh" dos "$tool" "$out/tool"
