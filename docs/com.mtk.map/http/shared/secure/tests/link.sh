#!/bin/sh
# sh tests/link.sh TOOL
set -eu
test "$#" = 1
tool=$(realpath "$1")
here=$(cd "$(dirname "$0")" && pwd)
dir=$(cd "$here/.." && pwd)
umask 077
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
sh "$dir/build.sh" "$tool" "$work/check" "$here/link_program.lm2" \
    "$here/link_test.lm2" "$dir/link.lm2" "$dir/keys.lm2"
(
    cd "$work"
    mkdir owner peer2 peer3 peer4 peer5 peer6 test
    ./check/product/lmx || { rc=$?; echo "link failed at $rc" >&2; exit "$rc"; }
    for key in owner/* peer[2-6]/*; do
        test "$(stat -c %a "$key")" = 600
        test "$(stat -c %s "$key")" = 32
    done
)
