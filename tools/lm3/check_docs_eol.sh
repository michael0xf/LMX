#!/bin/sh
# Usage: sh tools/lm3/check_docs_eol.sh PRODUCT [REPOSITORY]
set -eu
[ "$#" -ge 1 ] && [ "$#" -le 2 ] || { echo "usage: check_docs_eol.sh PRODUCT [REPOSITORY]" >&2; exit 2; }
product=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
[ -x "$product" ] || { echo "LM3 product is not executable: $product" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "${2:-$here/../..}" && pwd)
# The runner reads whitespace-delimited words. These two temporary names
# contain no whitespace regardless of the checkout and product paths.
work=$(mktemp -d /tmp/lmx-doc-eol.XXXXXX)
trap 'rm -rf "$work"' EXIT
cp "$here/check_docs_eol.lm3" "$work/check.lm3"
git -C "$root" ls-files --eol -z > "$work/git.eol"
if ! (cd "$root" && printf '%s\n%s\n' "$work/check.lm3" "$work/git.eol" | "$product") > "$work/out"; then
    cat "$work/out" >&2
    exit 2
fi
value=$(tail -n 1 "$work/out")
case "$value" in
    0|1) sed '$d' "$work/out"; exit "$value" ;;
    *) sed '$d' "$work/out" >&2; echo "LM3 check could not read the Git listing" >&2; exit 2 ;;
esac
