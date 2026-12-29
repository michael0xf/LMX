#!/bin/sh
# judge_ls.sh (helper, 26 December 2026): lists the judge's outputs (light, read-only) and the row count of each rows table.
set -u
echo "== judge folder"
ls -la /tmp/helper-case-program/judge 2>&1 | head -20
for f in /tmp/helper-case-program/judge/rows-*.tsv /tmp/judge-prep/rows-*.tsv; do
    [ -f "$f" ] || continue
    echo "== $f: $(wc -l < "$f") rows"
    echo "   identical: $(awk -F'\t' '$9 == 1' "$f" | wc -l); differing: $(awk -F'\t' '$9 != 1' "$f" | wc -l)"
    awk -F'\t' '$9 != 1 { print "   row " $1 " " $2 " exit old " $5 " new " $6 " diff " $7 " rows " $8 " msgs " $10 }' "$f" | head -12
done
echo "== done"
