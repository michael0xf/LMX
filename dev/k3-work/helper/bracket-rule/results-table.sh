#!/bin/sh
# results-table.sh (helper, 29 December 2026): the table of the bracket-rule probe. Each case of bracket-rule.tsv (its expected exit, from the sentence
# of the book's rule, or refused) is set against the outcome in the run's results.tsv (PASS, REFUSED with the tool's exit and words, or a TinyCC error
# of the product). match is yes where the outcome is the expected exit or the expected refusal; no otherwise. Nothing is fitted to the kernel.
# Run in WSL: sh results-table.sh [RESULTS.tsv]; writes results-table.tsv beside this table's source.
B=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/bracket-rule
R=${1:-/tmp/k3-coder-helper-bracket-r1/results.tsv}
{
  printf 'case\tform\ttype\troad\texpected\tcame_out\tmatch\n'
  awk -F '\t' -v OFS='\t' '
    FNR == NR { if ($0 ~ /^#/ || NF < 4) next; want[$1] = $4; next }
    /^#/ { next }
    {
      n = $1; split(n, a, "_"); e = want[n]; o = $2; m = "no"
      if (o == "PASS" && e ~ /^[0-9]+$/) m = "yes"
      if (o ~ /^REFUSED/ && e == "refused") m = "yes"
      if (o ~ /^REFUSED/ && e ~ /^refused:/) { w = substr(e, 9); m = (index(o, w) > 0) ? "yes" : "words" }
      print n, a[2], a[3], a[4], e, substr(o, 1, 230), m
    }' "$B/bracket-rule.tsv" "$R"
} > "$B/results-table.tsv"
echo "rows: $(($(wc -l < "$B/results-table.tsv") - 1))"
echo "match yes: $(awk -F '\t' '$7 == "yes"' "$B/results-table.tsv" | wc -l)  words (refused, words differ: to read): $(awk -F '\t' '$7 == "words"' "$B/results-table.tsv" | wc -l)  no: $(awk -F '\t' '$7 == "no"' "$B/results-table.tsv" | wc -l)"
echo "TCC product errors: $(grep -c 'TCC' "$B/results-table.tsv")"
