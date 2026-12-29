#!/bin/sh
# judge_count.sh (helper, 26 December 2026): the number of rows a judge run has written so far, and the rows that differ (light, read-only).
set -u
for f in /tmp/helper-case-program/judge/rows-*.tsv; do
    [ -f "$f" ] || continue
    echo "$f: rows $(wc -l < "$f")"
    echo "  identical: $(awk -F'\t' '$9 == 1' "$f" | wc -l)"
    echo "  differing: $(awk -F'\t' '$9 != 1' "$f" | wc -l)"
    awk -F'\t' '$9 != 1 { print "  row " $1 " " $2 " exit old " $5 " new " $6 " diff " $7 " rows " $8 " msgs " $10 }' "$f" | head -20
done
