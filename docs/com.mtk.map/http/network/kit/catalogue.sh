#!/bin/sh
# Build the two distinct catalogues from a single translation. Keep the
# standard build.sqlite for MCP and publish only the local copy as lmx.sqlite.
set -eu
[ "$#" = 3 ] || { echo "usage: sh catalogue.sh TOOL PRODUCT OUT/lmx.sqlite" >&2; exit 2; }
# Repacking an older Commander without this file remains supported.
# Do not mistake an operator's SQLite file for a generated catalogue.
if [ "$1" = --copy ]; then
    [ -e "$2" ] || exit 0
    if [ -L "$2" ] || [ ! -f "$2" ] || [ "$(dd if="$2" bs=1 skip=68 count=4 2>/dev/null)" != LMXD ]; then
        echo "Not an LMX DB catalogue: $2" >&2
        exit 2
    fi
    cp "$2" "$3/lmx.sqlite"
    exit 0
fi
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../../.." && pwd -P)
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
product=$(cd "$2" && pwd -P)
out=$3
test -s "$product/lmx.rows"
sqlite=$root/third_party/lmx_c99_compact/vendor/sqlite3
. "$root/tools/lmx_dev/target_row.sh"
# Both importers run on the build machine, including for Windows and musl.
case ${TARGET:-}:$(uname -s) in
    win:Linux|win:Darwin) CC=${HOSTCC:-tcc} ;;
    *:Darwin) CC=${HOSTCC:-${CC:-clang}} ;;
    *) CC=${HOSTCC:-${CC:-tcc}} ;;
esac
export CC
unset TARGET
# Even an explicit MCP source export must not publish source in the kit.
( export LMX_CATALOGUE_SOURCE=0; lmx_catalogue "$root" "$tool" "$product" )
# Cache this host tool beside the seed, as lmx_catalogue does.
key=$(cat "$here/catalogue.c" "$sqlite/lmx_sqlite3.c" "$sqlite/sqlite3.c" "$sqlite/sqlite3.h" | cksum | cut -d' ' -f1)
case $(uname -s) in
    MINGW*|MSYS*|CYGWIN*) suffix=.exe; set -- ;;
    *) suffix=; set -- -pthread -lm ;;
esac
helper=$(dirname "$tool")/kit-catalogue-$key$suffix
mkdir -p "$(dirname "$out")"
tmp=$(mktemp -d "$(dirname "$out")/.catalogue.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' HUP INT TERM
if [ ! -x "$helper" ]; then
    "$CC" -std=c99 -D_GNU_SOURCE -I"$sqlite" "$here/catalogue.c" "$sqlite/lmx_sqlite3.c" \
        -o "$tmp/kit-catalogue$suffix" "$@"
    mv -f "$tmp/kit-catalogue$suffix" "$helper"
fi
cp "$(dirname "$product")/build.sqlite" "$tmp/lmx.sqlite"
"$helper" "$tmp/lmx.sqlite" < "$product/lmx.rows"
if [ "${LMX_CATALOGUE_SOURCE:-0}" = 1 ]; then
    lmx_catalogue "$root" "$tool" "$product"
fi
mv -f "$tmp/lmx.sqlite" "$out"
