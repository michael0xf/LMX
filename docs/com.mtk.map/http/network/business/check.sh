#!/bin/sh
# From the repository root. Both tests use the normal Mix request runner.
set -eu
[ "$#" = 2 ] || { echo 'usage: sh check.sh TOOL BUSINESS_BUILD' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
apps=$(cd "$2" && pwd)
cases=$here/../checks
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
sh lmx-dev/libraries/check/build.sh "$1" "$work/check" "$(cat "$cases/program.lm2")" \
    "$cases/mix.lm2" "$cases/mix_session.lm2" "$cases/machine.lm2" "$cases/session.lm2"
for kind in orders stock; do
    echo "Mix $kind"
    mkdir "$work/$kind"
    CHECK_EXE="$apps/$kind/product/lmx" CHECK_WORK="$work/$kind" \
        "$work/check/product/lmx" < "$here/$kind.jsonl"
done
