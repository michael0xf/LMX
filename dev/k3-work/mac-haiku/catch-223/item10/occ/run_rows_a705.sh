#!/bin/sh
# run_rows_a705.sh (mac-haiku, 26 December 2026): each row of item10/occ/ACCEPTANCE-ROWS.tsv once over a705e6c4e with the item-10 patch: the kernel
# build/mac-haiku/a705p and its product build/mac-haiku/a705p-gen/b/3/lmx, through the acceptance's own reading of a row (the test file, the entry).
# The verdicts are made afterwards by summarize_rows.py. One memory-window job; the rows run one after another (they share the tests folder).
set -u
D=dev/k3-work/mac-haiku/catch-223/item10/occ
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
K=build/mac-haiku/a705p
T=build/mac-haiku/a705p-gen/b/3/lmx
O=build/mac-haiku/a705-rows
rm -rf "$O"; mkdir -p "$O"
tail -n +2 "$D/ACCEPTANCE-ROWS.tsv" | while IFS="$(printf '\t')" read -r CASE FILE ENTRY EXPECTED NOTE; do
  python3 -B "$RUN" "$K" "$T" "$D/tests/$FILE" "$ENTRY" "$O/$CASE" < /dev/null > "$O/$CASE.log" 2>&1
  echo "$CASE: exit $?"
done
echo "rows done"
