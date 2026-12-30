#!/bin/sh
# The same kernel test bodies run with each target's actual C layout.
set -eu
[ "$#" = 2 ] || { echo "usage: generate-checks.sh HOST_TOOL OUT" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
tests=$here/../../../../lmx-dev/kernel-3/tests
mkdir -p "$2"
out=$(cd "$2" && pwd)
src=$(mktemp -d "$out/.checks.XXXXXXXX")
trap 'rm -rf "$src"' EXIT
mkdir "$src/checks"
for name in base physical memory thread thread_stack mail child running_message parser_parallel graph_dump platforms_same platforms_operation; do
    cp "$tests/$name.lm2" "$src/checks/"
done
{
    printf '%s\n' 'recipe:' '    packages: checks' '    product: "lmx.c"'
    cat "$here/targets.lm2"
    printf '%s\n' '    checks:'
} > "$src/recipe.lm2"
"$1" "$src/recipe.lm2" "$src" "$here/checks.lm2" "$out"
