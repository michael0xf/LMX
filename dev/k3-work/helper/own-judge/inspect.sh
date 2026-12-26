#!/bin/sh
# helper, 25 December 2026: read-only facts of the case table and of the products of an acceptance folder, for the design of tools/lm3/own_judge.lm3.
# Usage: sh inspect.sh CASES_TSV ACCEPTANCE_DIR
C=$1
A=$2
echo "lines: $(wc -l < "$C")"
printf 'last byte: '
tail -c 1 "$C" | od -An -c
TAB=$(printf '\t')
DTAB=$(printf '\t\t')
echo "lines with two consecutive tabs: $(grep -c "$DTAB" "$C")"
echo "lines that start with a tab: $(grep -c "^$TAB" "$C")"
awk -F '\t' '{ e = 0; for (i = 1; i <= 4; i++) if ($i == "") e = 1; if (e) n++ } END { print "rows with an empty field among 1-4 (awk split): " n + 0 }' "$C"
awk -F '\t' '$5 ~ /^(whole|own):/ { n++ } END { print "rows whose note (5th field) starts whole: or own: " n + 0 }' "$C"
awk -F '\t' '$1 ~ /^#/ { n++ } END { print "comment rows (name starts with #): " n + 0 }' "$C"
echo "rows with says=:"
grep -n 'says=' "$C" | cut -c1-220
echo "products (lmx.c): $(ls -d "$A"/*/product/lmx.c | wc -l) files"
for f in "$A"/*/product/lmx.c; do wc -c < "$f"; done | awk '{ s += $1; if ($1 > m) m = $1; if ($1 == 0) z++; n++ } END { print "sizes: total " s " bytes, largest " m ", empty " z + 0 " of " n }'
echo "sample own product size: $(wc -c < "$A/arrays/product/lmx.c") bytes"
