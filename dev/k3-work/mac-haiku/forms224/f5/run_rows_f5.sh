#!/bin/sh
# run_rows_f5.sh (mac-haiku, 26 December 2026): each row of forms224/f5/ACCEPTANCE-ROWS.tsv once over clean a705e6c4e: the kernel build/mac-haiku/a705c
# and its product build/mac-haiku/a705c-gen/b/3/lmx. The verdicts are made by summarize_f5.py. One memory-window job; the rows run in turn.
set -u
D=dev/k3-work/mac-haiku/forms224/f5
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
K=build/mac-haiku/a705c
T=build/mac-haiku/a705c-gen/b/3/lmx
O=build/mac-haiku/f5-rows
rm -rf "$O"; mkdir -p "$O"
tail -n +2 "$D/ACCEPTANCE-ROWS.tsv" | while IFS="$(printf '\t')" read -r CASE FILE ENTRY EXPECTED NOTE; do
  python3 -B "$RUN" "$K" "$T" "$D/tests/$FILE" "$ENTRY" "$O/$CASE" < /dev/null > "$O/$CASE.log" 2>&1
  echo "$CASE: exit $?"
done
echo "rows done"
