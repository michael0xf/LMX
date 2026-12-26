#!/bin/sh
# From the checkout root, Linux with glibc. The recipe uses the kernel in TOOL.
set -eu
[ "$#" = 2 ] && [ ! -e "$2" ] || {
    echo "usage: sh $0 TOOL NEW_OUTPUT_DIRECTORY" >&2
    exit 2
}
export LC_ALL=C
here=$(cd "$(dirname "$0")" && pwd)
dir=$(cd "$(dirname "$1")" && pwd)
tool=$dir/$(basename "$1")
mkdir -p "$2/src/modules" "$2/product"
out=$(cd "$2" && pwd)
cp "$here/mail.lm2" "$out/src/modules/"
(cd "$out" && "$tool" "$here/recipe.lm2" "$out/src" "$here/program.lm2" "$out/product")
. tools/lmx_dev/target_row.sh
lmx_target "$dir/lmx.build" "${ATOMIC:-}"
"${CC:-tcc}" $CFLAGS "$out/product/lmx.c" -o "$out/product/lmx" $LIBS
"$out/product/lmx" 2>"$out/stats"
# Total includes large allocations obtained via mmap. Ignore the per-arena rows.
awk '
    /^Total \(incl. mmap\):/ { total = 1 }
    total && /^in use bytes/ {
        total = 0
        n++
        if (n == 1) first = $NF
        last = $NF
        print n * 100, last
    }
    END {
        if (n != 10 || !first || !last) exit 2
        print "in use, bytes, 1000 minus 100:", last - first
        if (last - first > 1048576) exit 1
    }
' "$out/stats"
