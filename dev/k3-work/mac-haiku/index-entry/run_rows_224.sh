#!/bin/sh
# run_rows_224.sh KERNEL KIND (mac-haiku, 26 December 2026): the index-entry rows of one kind (tr or in), each once over the 224 base product
# build/mac-haiku/join224-full/base-gen/b/3/lmx; the answers are read afterwards from the logs. One memory-window job per kind.
set -u
D=dev/k3-work/mac-haiku/index-entry
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
K=$1; KIND=$2
T=build/mac-haiku/join224-full/base-gen/b/3/lmx
O=build/mac-haiku/ie224-rows
mkdir -p "$O"
tail -n +2 "$D/ACCEPTANCE-ROWS.tsv" | while IFS="$(printf '\t')" read -r CASE FILE ENTRY EXPECTED NOTE QUESTION; do
  case "$CASE" in *_$KIND) ;; *) continue ;; esac
  python3 -B "$RUN" "$K" "$T" "$D/tests/$FILE" "$ENTRY" "$O/$CASE" < /dev/null > "$O/$CASE.log" 2>&1
  echo "$CASE: exit $?"
done
echo "rows done ($KIND)"
