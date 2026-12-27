#!/bin/sh
# From the repository root, after temporary/build.sh.
set -eu
[ "$#" -eq 3 ] || { echo 'site_syntax.sh TOOL NEW_DIRECTORY ENGINE_DIRECTORY' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
CHECK_NODE=$(command -v node)
CHECK_ENGINE=$(cd "$3/engine" && pwd)/lmx
CHECK_SITE=$here/site_syntax.mjs
sh lmx-dev/libraries/check/build.sh "$1" "$2" 'SiteSyntax.start\run()' \
    "$here/../host.lm2" "$here/site_syntax.lm2" >&2
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
case "$work" in *[[:space:]]*) echo 'Use TMPDIR without spaces' >&2; exit 2;; esac
export CHECK_NODE CHECK_ENGINE CHECK_SITE
CHECK_WIRE=$work/wire.lmx "$2/product/lmx"
