#!/bin/sh
# run_rows_patched.sh (mac-haiku, 26 December 2026): each row of ACCEPTANCE-ROWS.tsv once over the patched join (both-root, the product both-gen),
# the test file of package-225/tests, its entry, the exit compared with the table. On this Mac the acceptance itself (WSL) is not run:
# run_case_full runs the same file with the same entry and gives the same exit. One memory-window job.
set -u
P=dev/k3-work/mac-haiku/package-225
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
K=build/mac-haiku/join224-full/both-root
T=build/mac-haiku/join224-full/both-gen/b/3/lmx
O=build/mac-haiku/pkg225-rows
mkdir -p $O
tail -n +2 $P/ACCEPTANCE-ROWS.tsv | while IFS="$(printf '\t')" read -r CASE FILE ENTRY EXPECTED NOTE; do
  python3 -B "$RUN" "$K" "$T" "$P/tests/$FILE" "$ENTRY" "$O/$CASE" < /dev/null > "$O/$CASE.log" 2>&1
  GOT=$(grep -o 'program exit: [0-9-]*' "$O/$CASE.log" | tail -n 1 | sed 's/program exit: //')
  printf '%s\t%s\t%s\t%s\n' "$CASE" "$ENTRY" "$EXPECTED" "${GOT:-none}"
done > $O/results.tsv
echo "done: $O/results.tsv"
