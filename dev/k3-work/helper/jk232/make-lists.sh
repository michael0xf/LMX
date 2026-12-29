#!/bin/sh
# make-lists.sh (helper, 29 December 2026): writes the case lists of the 151-case batch (cases-<family>.txt beside this script) from the 232 table, with the
# same rule as jk232-batches.sh: a case whose name matches two families belongs to the first in the order merge, instance, thread, collect, letter; of the
# letters only the first 60 in the table's order. Reads the table only; runs no harness. Used by l232-run.sh on the ref that opus names (232L).
T=/c/Nyasha_Planet/LMX/dev/k3-work/opus/base232/acceptance_cases-232.tsv
D=$(cd "$(dirname "$0")" && pwd)
claimed=$D/cases-claimed.tmp
: > "$claimed"
for fam in merge instance thread collect letter; do
  awk -F'\t' '!/^#/ && NF > 1 && tolower($1) ~ /'"$fam"'/ {print $1}' "$T" | grep -vxF -f "$claimed" > "$D/cases-$fam.all.tmp"
  if [ "$fam" = letter ]; then head -n 60 "$D/cases-$fam.all.tmp" > "$D/cases-$fam.txt"; else cp "$D/cases-$fam.all.tmp" "$D/cases-$fam.txt"; fi
  cat "$D/cases-$fam.all.tmp" >> "$claimed"
  echo "$fam: in the batch $(grep -c . "$D/cases-$fam.txt"), not claimed by an earlier family $(grep -c . "$D/cases-$fam.all.tmp")"
done
rm -f "$claimed" "$D"/cases-*.all.tmp
echo "total: $(cat "$D/cases-merge.txt" "$D/cases-instance.txt" "$D/cases-thread.txt" "$D/cases-collect.txt" "$D/cases-letter.txt" | grep -c .)"
