#!/bin/bash
# From the root, on Linux x86-64. Print the compact start and executed
# instructions of the same arithmetic method with the two tools.
set -eu
[[ $# = 2 ]]
here=$(cd "$(dirname "$0")" && pwd)
repo=$PWD
first=$(realpath "$1")
last=$(realpath "$2")
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
mkdir -p "$d/src/test"
cp "$here/plain.lm2" "$d/src/test/plain.lm2"
printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$d/src/recipe.lm2"
printf 'NoMap.run()\n' > "$d/src/program.lm2"
. tools/lmx_dev/target_row.sh
measure() (
    mkdir "$d/$2"
    cd "$d/$2"
    "$1" "$d/src/recipe.lm2" "$d/src" "$d/src/program.lm2" "$PWD"
    lmx_target "$1.build" ""
    gcc $CFLAGS -O0 -S -I"$repo/third_party/sljit/sljit_src" lmx.c -o orig.s
    python3 "$here/blocks.py" < orig.s > measured.s
    gcc -no-pie -o lmx measured.s "$here/total.c" $LIBS
    ./lmx > count
    wc -c lmx.lmx
    cat count
)
ulimit -s 65536
measure "$first" before
measure "$last" after
cmp "$d"/{before,after}/lmx.lmx
cmp "$d"/{before,after}/count
