#!/bin/sh
# Lines of the C that the probe printed (product.orig.c, the copy product_rounds.sh keeps of the text as it was printed), each with the
# head of the function it stands in: the name of the head is the path of the L1 method (l_Module_group_method_hash).
# Usage: sh c_lines.sh <folder of product_rounds.sh in the VM> <line> [<line> ...]
set -u
OUT="$1"
shift
for line in "$@"
do
    head=$(awk -v n="$line" 'NR<=n && /^[A-Za-z_].*\)$/ {h=NR} NR==n {print h+0}' "$OUT/product.orig.c")
    echo "=== C $line  in: $(sed -n "${head}p" "$OUT/product.orig.c" | cut -c1-200)"
    sed -n "${line}p" "$OUT/product.orig.c" | cut -c1-330
done
