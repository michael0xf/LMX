#!/bin/sh
# Isolated port test. Uses the same sodium sources as the tree owner.
set -eu
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../../.." && pwd -P)
LMX_LIBRARIES=$root/third_party/lmx_c99_compact/vendor
CC=${CC:-cc}
umask 077
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
work=$(cd "$work" && pwd -P)
. "$root/tools/lmx_dev/packages.sh"
CFLAGS=-D_GNU_SOURCE LIBS= LMX_CSOURCES= suffix=
case $(uname -s) in
    Darwin) CFLAGS="$CFLAGS -D_DARWIN_C_SOURCE -pthread"; LIBS=-lm ;;
    MSYS*|MINGW*|CYGWIN*) suffix=.exe ;;
    *) CFLAGS="$CFLAGS -pthread"; LIBS=-lm ;;
esac
packages_write "$root/lmx-dev/libraries/crypto" crypto "$work/rows" || exit 2
packages_apply "$work/rows"
set --
for src in $LMX_CSOURCES; do
    obj=$work/$(basename "$src").o
    "$CC" $CFLAGS -std=c99 -c "$src" -o "$obj"
    set -- "$@" "$obj"
done
if [ -n "$suffix" ]; then set -- "$@" "$here/../win/pins_advapi32.def"; fi
for test in check_files check_resume_port check_receipts; do
    exe=$work/$test$suffix
    "$CC" $CFLAGS -std=c99 -Wimplicit-function-declaration -Werror -I"$LMX_LIBRARIES/cjson" \
        "$here/$test.c" "$LMX_LIBRARIES/cjson/cJSON.c" "$@" $LIBS -o "$exe"
    mkdir "$work/$test.tmp"
    (cd "$work/$test.tmp" && "$exe")
done
