#!/bin/sh
# Complete the terminal or desktop distribution. KIT is an isolated staging directory.
set -eu
[ "$#" = 2 ] || exit 2
kit=$1
client=$2
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../../.." && pwd -P)
lib=$root/lmx-dev/libraries
v=$root/third_party/lmx_c99_compact/vendor
. "$here/digest.sh"
case "$LMX_KIT_VERSION" in ''|*[!A-Za-z0-9._-]*) exit 2 ;; esac
case "$TARGET" in
    linux)
        suffix=
        set -- -pthread
        for bin in "$kit"/check/lmx "$kit"/pair/lmx-pair "$kit"/client/lmx "$kit"/tree/lmx "$kit"/terminal/lmx; do
            needed=$(readelf -Wd "$bin")
            case "$needed" in *"[libatomic.so.1]"*) set -- -DKIT_NEEDS_LIBATOMIC -ldl -pthread; break ;; esac
        done ;;
    win) suffix=.exe; set -- -municode -lws2_32 "$here/../win/pins_advapi32.def" ;;
    mac) suffix=; set -- -D_DARWIN_C_SOURCE ;;
    *) exit 2 ;;
esac
sh "$here/licenses.sh" "$kit" "$TARGET"
# The site still advertises the previous release while these ZIPs are being tested.
# Only the first step describes the desktop release. Android can ship separately.
for lang in ru en; do
    sed -E "/^1[.] /s/[0-9]+-r[0-9]+/$LMX_KIT_VERSION/g" "$root/html/commander-download.$lang.md" >"$kit/README.$lang.md"
done
# File names are fixed by pack.sh. Do not include settings, operator data,
# developer tools, input paths, or anything left by an earlier installation.
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP
(
    cd "$kit"
    set -- check pair client terminal tree
    if [ -d window ]; then
        set -- "$@" window
        echo '#define KIT_WINDOW 1'
    fi
    find "$@" -type f >"$tmp/files"
    LC_ALL=C sort "$tmp/files" >"$tmp/ordered"
    printf '#define KIT_VERSION "%s"\n' "$LMX_KIT_VERSION"
    echo 'static const struct kit_file kit_files[] = {'
    while IFS= read -r file; do
        case "$file" in *[!a-zA-Z0-9_./-]*) exit 2 ;; esac
        value=$(digest "$file")
        [ "${#value}" = 64 ] || exit 2
        printf '    {"%s","%s"},\n' "$file" "$value"
    done < "$tmp/ordered"
    echo '    {NULL,NULL} };'
) > "$tmp/kit_files.h"
# Reuse the same libsodium objects already built for the target client.
. "$root/tools/lmx_dev/packages.sh"
packages_machine() { echo "$TARGET"; }
LMX_LIBRARIES=$v
CFLAGS= LIBS= LMX_CSOURCES=
packages_write "$lib/crypto" crypto "$tmp/rows" || exit 2
packages_apply "$tmp/rows" || exit 2
"$CC" -std=c99 -Werror -Wimplicit-function-declaration -I"$lib/wwm" \
    -DLMX_DISTRIBUTION -I"$tmp" $CFLAGS "$here/mix.c" "$client"/objects/*.o \
    "$@" $LIBS -o "$kit/lmx$suffix"
