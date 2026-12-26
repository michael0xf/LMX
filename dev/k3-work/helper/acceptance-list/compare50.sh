#!/bin/bash
# compare50.sh SINGLE_OUT LIST_OUT (helper, 26 December 2026): the acceptance's two runs of the same rows compared row by row: the verdict
# of each row (results.tsv, the second field), the C of each product (cmp), and whether the tool's own output of the row is the same text
# (informative: the list road writes its words in one stream, so the order of the two streams may differ). Prints one line per row and a
# count. Reads only the two out folders (WSL).
set -u
A=${1:?the one-by-one road out folder}
B=${2:?the list road out folder}
same=0
differ=0
while IFS=$'\t' read -r name verdict; do
    [ -n "$name" ] || continue
    other=$(awk -F'\t' -v n="$name" '$1 == n { sub(/^[^\t]*\t/, ""); print; exit }' "$B/results.tsv")
    if [ "$verdict" = "$other" ]; then vs=equal; else vs="DIFF"; fi
    if [ -f "$A/$name/product/lmx.c" ] && [ -f "$B/$name/product/lmx.c" ]; then
        cmp -s "$A/$name/product/lmx.c" "$B/$name/product/lmx.c" && cs=equal || cs=DIFF
    elif [ ! -f "$A/$name/product/lmx.c" ] && [ ! -f "$B/$name/product/lmx.c" ]; then
        cs=none
    else
        cs=ONE-SIDED
    fi
    ta=$(cat "$A/$name/tool.out" "$A/$name/tool.err" 2> /dev/null | sed 's/  */ /g' | tr -s '\n' | sort | tr -d '\n')
    tb=$(cat "$B/$name/tool.out" "$B/$name/tool.err" 2> /dev/null | sed 's/  */ /g' | tr -s '\n' | sort | tr -d '\n')
    if [ "$ta" = "$tb" ]; then tx=same-text; else tx=text-differs; fi
    if [ "$vs" = equal ] && { [ "$cs" = equal ] || [ "$cs" = none ]; }; then same=$((same + 1)); else differ=$((differ + 1)); fi
    echo "$name | verdict $vs: [$verdict] | C $cs | tool text $tx"
done < <(grep -v '^#' "$A/results.tsv")
echo "rows equal in verdict and C: $same; rows not equal: $differ"
