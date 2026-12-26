#!/bin/bash
# compare_runs.sh A B (helper, 26 December 2026): case by case, the two runs A and B (tags such as single-1 and list-1) compared: the
# product folders byte by byte (diff -r), the words with the run's own folder replaced by R (so that the paths do not count), and the
# codes of the case lines. Then the acceptance's own product of the same case (the folder it prepared and translated), when it exists.
# Prints one line per case and a count. WSL only. Reads /tmp/k3-coder-lm3list-*, writes nothing.
set -u
A=${1:?run A}
B=${2:?run B}
PREP=/tmp/k3-coder-lm3list-prep
RUNS=/tmp/k3-coder-lm3list-runs
same=0
differ=0
for name in $(cut -f1 "$RUNS/$A.list"); do
    pa="$RUNS/$A/$name/product"
    pb="$RUNS/$B/$name/product"
    if [ -d "$pa" ] && [ -d "$pb" ] && diff -r "$pa" "$pb" > /dev/null 2>&1; then
        product=equal
    elif [ ! -d "$pa" ] && [ ! -d "$pb" ]; then
        product=none-both
    else
        product=DIFF
    fi
    wa=$(sed "s#$RUNS/$A/#R/#g" "$RUNS/$A/$name.words" 2> /dev/null | cmp -s - <(sed "s#$RUNS/$B/#R/#g" "$RUNS/$B/$name.words" 2> /dev/null) && echo equal || echo DIFF)
    ca=$(awk -v n="$name" '$1=="case" && $2==n {print $4}' "$RUNS/$A.stream")
    cb=$(awk -v n="$name" '$1=="case" && $2==n {print $4}' "$RUNS/$B.stream")
    acc=none
    if [ -f "$PREP/$name/product/lmx.c" ] && [ -f "$pa/lmx.c" ]; then
        cmp -s "$PREP/$name/product/lmx.c" "$pa/lmx.c" && acc=equal || acc=DIFF
    fi
    [ "$product" = equal ] && [ "$wa" = equal ] && [ "$ca" = "$cb" ] && same=$((same + 1)) || differ=$((differ + 1))
    echo "$name codes $A=${ca:-none} $B=${cb:-none} product:$product words:$wa acceptance-C:$acc"
done
echo "cases equal in product, words and code: $same; not equal: $differ"
