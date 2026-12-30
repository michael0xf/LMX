#!/bin/sh
# Use the existing two-actor acceptance case without rewriting its body.
set -eu
[ "$#" = 1 ] || { echo 'usage: actors.sh HOST_TOOL' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
src=$here/../../../../../../lmx-dev/kernel-3/programs/group_two_threads.lm2
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
trap 'exit 1' INT TERM HUP
ulimit -s 65536
mkdir "$out/product"
{
    printf '%s\n' 'recipe:' '    start: full' '    product: "lmx.c"'
    cat "$here/../../targets.lm2"
    printf '%s\n' '    checks:'
} >"$out/recipe.lm2"
# The accepted exit code of this test is 40. Map just that code to
# success so the generic FreeDOS runner can check the program's status.
cat "$src" >"$out/main.lm2"
printf '\n%s\n%s\n%s\n' 'if: Probe\turn() != 40' '    return: 1' 'return: 0' >>"$out/main.lm2"
"$1" "$out/recipe.lm2" "$out" "$out/main.lm2" "$out/product"
sh "$here/../build.sh" "$out/product" "$out/dos"
TIMEOUT=${TIMEOUT:-600} sh "$here/boot.sh" lmx "$out/dos/tool/lmx.exe" "$out/dos/tool/lmx.lmx"
echo 'LMX actors: two workers, 100 answers PASS'
