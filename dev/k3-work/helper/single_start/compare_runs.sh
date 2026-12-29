#!/bin/bash
# compare_runs.sh A B (helper, 26 December 2026): case by case, the two runs A and B (tags such as single-1 and list-1) compared:
#   product:  the product folders, byte for byte (diff -r); equal, DIFF, or none-both when neither run made one (a refused case);
#   words:    the words of the case, RUNS/TAG/<case>/<case>.words (both roads write them there), with each run's own folder shown as R,
#             so that the paths do not count; a missing file is MISSING, never equal;
#   codes:    the exit codes of the case lines of the two streams;
#   acceptance-C: the C of the product the acceptance made for the same case (PREP/<case>/product/lmx.c), when both exist.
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
    wa_file="$RUNS/$A/$name/$name.words"
    wb_file="$RUNS/$B/$name/$name.words"
    if [ -f "$wa_file" ] && [ -f "$wb_file" ]; then
        if diff <(sed "s#$RUNS/$A/#R/#g" "$wa_file") <(sed "s#$RUNS/$B/#R/#g" "$wb_file") > /dev/null 2>&1; then
            words=equal
        else
            words=DIFF
        fi
    else
        words=MISSING
    fi
    ca=$(awk -v n="$name" '$1=="case" && $2==n {print $4}' "$RUNS/$A.stream")
    cb=$(awk -v n="$name" '$1=="case" && $2==n {print $4}' "$RUNS/$B.stream")
    acc=none
    if [ -f "$PREP/$name/product/lmx.c" ] && [ -f "$pa/lmx.c" ]; then
        cmp -s "$PREP/$name/product/lmx.c" "$pa/lmx.c" && acc=equal || acc=DIFF
    fi
    if [ "$product" != DIFF ] && [ "$words" = equal ] && [ -n "$ca" ] && [ "$ca" = "$cb" ]; then
        same=$((same + 1))
    else
        differ=$((differ + 1))
    fi
    echo "$name codes $A=${ca:-none} $B=${cb:-none} product:$product words:$words acceptance-C:$acc"
done
echo "cases equal in product, words and code: $same; not equal: $differ"
