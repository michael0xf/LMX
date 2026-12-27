#!/bin/sh
# run_part2_a705.sh (mac-haiku, 26 December 2026): each row of part2/ACCEPTANCE-ROWS.tsv once over a705e6c4e with the part-2 patches: the kernel
# build/mac-haiku/a705p2 and its product build/mac-haiku/a705p2-gen/b/3/lmx. The verdicts are made by summarize_part2.py. One memory-window job.
set -u
D=dev/k3-work/mac-haiku/catch-223/item10/part2
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
K=build/mac-haiku/a705p2
T=build/mac-haiku/a705p2-gen/b/3/lmx
O=build/mac-haiku/a705-part2-rows
rm -rf "$O"; mkdir -p "$O"
tail -n +2 "$D/ACCEPTANCE-ROWS.tsv" | while IFS="$(printf '\t')" read -r CASE FILE ENTRY EXPECTED NOTE; do
  python3 -B "$RUN" "$K" "$T" "$D/tests/$FILE" "$ENTRY" "$O/$CASE" < /dev/null > "$O/$CASE.log" 2>&1
  echo "$CASE: exit $?"
done
echo "rows done"
