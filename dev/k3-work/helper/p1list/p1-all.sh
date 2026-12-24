#!/bin/sh
# helper, 24 December 2026: the program-only start over the acceptance of join188 (its results.tsv): for each case with a product, p1-one.sh
# builds and runs the program-only copy; the run's output is compared with the acceptance's own output (run.out) and its exit with 0 (PASS).
# The summary: case, the acceptance's result, the copy's status, its exit, whether its output is the same, the first lines of its output and errors.
# Usage: [CASES="a b c"] p1-all.sh   (CASES: only these cases; else all of results.tsv)
set -u
A=/tmp/k3-coder-fast-j188/generations/acceptance
R=${R:-/tmp/k3-helper-p1list}
S=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/run/p1list
rm -rf "$R" && mkdir -p "$R" || exit 2
TSV=$R/summary.tsv
printf 'case\taccept\tstatus\texit\tsame_output\tfirst_stdout\tfirst_stderr\n' > "$TSV"
LIST=${CASES:-$(awk -F'\t' '{print $1}' "$A/results.tsv")}
for C in $LIST; do
    d=$A/$C
    acc=$(awk -F'\t' -v c="$C" '$1 == c {print $2}' "$A/results.tsv" | cut -d' ' -f1)
    if [ ! -f "$d/product/lmx.c" ] || [ ! -f "$d/product/lmx.lmx" ]; then
        printf '%s\t%s\tno-product\t\t\t\t\n' "$C" "$acc" >> "$TSV"
        continue
    fi
    sh "$S/p1-one.sh" "$d" "$R/$C"
    st=$(cat "$R/$C/status" 2>/dev/null)
    ex=$(cut -d' ' -f2 "$R/$C/exit.txt" 2>/dev/null)
    same=no
    if [ -f "$R/$C/run.out" ] && [ -f "$d/run.out" ] && cmp -s "$R/$C/run.out" "$d/run.out"; then same=yes; fi
    fo=$(head -c 120 "$R/$C/run.out" 2>/dev/null | tr '\n\t' '  ')
    fe=$(head -c 160 "$R/$C/run.err" 2>/dev/null | tr '\n\t' '  ')
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$C" "$acc" "$st" "$ex" "$same" "$fo" "$fe" >> "$TSV"
done
echo "p1-all done" >> "$R/done.txt"
