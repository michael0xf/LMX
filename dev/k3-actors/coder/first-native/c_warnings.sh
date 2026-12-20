#!/bin/sh
# The warnings of the first compile of a folder of product_rounds.sh (compile.first.out): for each KIND of warning, its number, the
# functions the lines stand in (the head of the function: the path of the L1 method) and the first two lines of C with the lines before.
# Usage: sh c_warnings.sh <folder of product_rounds.sh in the VM> [<kinds to show, 6>]
set -u
OUT="$1"
SHOW="${2:-6}"
cd "$OUT" || exit 2
echo "--- the warnings of the first compile by kind:"
sed 's/^product\.c:[0-9]*: //' compile.first.out | sort | uniq -c | sort -rn | cut -c1-160
grep "warning:" compile.first.out | sed 's/^product\.c:\([0-9]*\): .*/\1/' > warning.lines
sort -u warning.lines | head -400 > warning.sorted
echo "--- for each kind: the functions (their number) and the first two lines:"
cut -f2 -d' ' compile.first.out | sed 's/^[a-z]*: //' | sort | uniq -c | sort -rn | head -"$SHOW" | awk '{ $1 = ""; print substr($0, 2) }' | while read -r kind
do
    echo "=== $kind"
    grep -F "$kind" compile.first.out | sed 's/^product\.c:\([0-9]*\): .*/\1/' | head -400 > kind.lines
    : > kind.functions
    while read -r line
    do
        awk -v n="$line" 'NR<=n && /^[A-Za-z_].*\)$/ {h=$0} NR==n {print substr(h, 1, 120)}' product.orig.c >> kind.functions
    done < kind.lines
    sed 's/(.*//' kind.functions | sort | uniq -c | sort -rn | head -8
    echo "    the first two lines:"
    head -2 kind.lines | while read -r line
    do
        echo "    C $line in $(awk -v n="$line" 'NR<=n && /^[A-Za-z_].*\)$/ {h=$0} NR==n {print substr(h, 1, 110)}' product.orig.c | sed 's/(.*//')"
        echo "        $(sed -n "${line}p" product.orig.c | cut -c1-220)"
    done
done
