#!/bin/sh
# LMX_SDK_TOOL=/path/to/lmx sh embed.sh OUT/product/lmx.rows OUT/lmx_mcp_catalogue.h
# Use the normal catalogue publisher's validation and public-method policy.
# The projection and the publisher both run on the host, including cross builds.
set -eu
[ "$#" = 2 ] && [ -s "$1" ] || exit 2
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../.." && pwd -P)
out=$(cd "$(dirname "$1")/.." && pwd -P)
[ "$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")" = "$out/product/lmx.rows" ] || exit 2
tool=${LMX_SDK_TOOL:-${TOOL:-}}
[ -n "$tool" ] && [ -x "$tool" ] || { echo 'Set LMX_SDK_TOOL to the host Tool.' >&2; exit 2; }
tool=$(cd "$(dirname "$tool")" && pwd -P)/$(basename "$tool")
work=$(mktemp -d "$out/.catalogue-XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT HUP TERM
export CC=${HOSTCC:-gcc} LMX_CATALOGUE_SOURCE=0
unset TARGET
. "$root/tools/lmx_dev/target_row.sh"
lmx_catalogue "$root" "$tool" "$out/product"
vendor=$root/third_party/lmx_c99_compact/vendor/sqlite3
"$CC" -std=c99 -D_GNU_SOURCE -pthread -I"$vendor" "$here/project.c" "$vendor/lmx_sqlite3.c" -lm -o "$work/project"
"$work/project" "$out/build.sqlite" > "$work/image.h"
cat "$here/open.h" >> "$work/image.h"
mv "$work/image.h" "$2"
