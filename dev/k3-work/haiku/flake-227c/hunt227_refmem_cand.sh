#!/bin/sh
# hunt227_refmem_cand.sh LIST (haiku, 27 Dec 2026; Opus: the tool under memcheck on other refusing rows, one by one, after the flake): the candidate
# tool (/tmp/k3-coder-fast-j227c/generations/tool-gcc/lmx.c, built here with gcc -g -O0 and the switches of its lmx.build, its text beside it) under
# valgrind memcheck, on each case of LIST (refmem-rows.txt: thirty refusing rows of different words, picked by hunt227_pick30.py from the former
# tree's table; each case is read from the candidate's acceptance table: its file, its entry and its note). Each row goes through cand_row.sh (the
# runner's preparation, the note's start mode, the long way) with the tool's wrapper. Per row: refmem-cand/<case>/ (row.tsv, valgrind.log,
# memcheck.txt from memfirst.py); one line in refmem-cand/summary.tsv: case, translate, invalid reads, the ERROR SUMMARY, the words.
# Usage in the room: ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt227_refmem_cand.sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/hunt227/refmem-rows.txt
set -u
LIST=${1:?the list of case names}
H=/tmp/k3-haiku-flake
# the root of 227 (commit 7098bae00): the table of 227 is read from it (see cand_table.sh)
CK=/tmp/k3-haiku-227/root
TABLE=$CK/tools/lmx_dev/acceptance_cases.tsv
SRC=/tmp/k3-coder-fast-j227c/generations/tool-gcc
HERE=$(cd "$(dirname "$0")" && pwd)
W=$H/refmem-cand
rm -rf "$W"
mkdir -p "$W/tool" || exit 2
cp "$SRC/lmx.c" "$SRC/lmx.build" "$SRC/lmx.lmx" "$W/tool/" || exit 3
SW=$(grep '^default.switches=' "$W/tool/lmx.build" | cut -d= -f2-)
LIBS=""
for l in $(grep '^default.libraries=' "$W/tool/lmx.build" | cut -d= -f2-); do LIBS="$LIBS -l$l"; done
( cd "$W/tool" && gcc -g -O0 $SW -o lmx lmx.c $LIBS ) > "$W/tool/compile.out" 2>&1 || { echo "TOOL DEBUG BUILD FAILED"; exit 4; }
echo "tool debug build: sha16 $(sha256sum "$W/tool/lmx" | cut -c1-16)"
printf 'case\ttranslate\tinvalid_reads\terror_summary\twords\n' > "$W/summary.tsv"
n=0
while read -r case <&3; do
  [ -n "$case" ] || continue
  n=$((n + 1))
  line=$(grep -v '^#' "$TABLE" | awk -F'\t' -v c="$case" '$1 == c')
  if [ -z "$line" ]; then printf '%s\tNOCASE\t-\t-\t-\n' "$case" >> "$W/summary.tsv"; continue; fi
  file=$(printf '%s' "$line" | cut -f2)
  entry=$(printf '%s' "$line" | cut -f3)
  note=$(printf '%s' "$line" | cut -f5)
  R=$W/$case
  mkdir -p "$R" || exit 2
  printf '#!/bin/sh\nexec valgrind --tool=memcheck --track-origins=yes --num-callers=30 --log-file=%s/valgrind.log %s/tool/lmx "$@"\n' "$R" "$W" > "$R/tool-under-valgrind.sh"
  chmod +x "$R/tool-under-valgrind.sh"
  ( LMX_TOOL_PATH="$R/tool-under-valgrind.sh" ULIM=4194304 sh "$HERE/cand_row.sh" "$CK" "$CK/lmx-dev/kernel-3/tests/$file" "$entry" "$R/row" "$note" < /dev/null > "$R/row.tsv" 2>&1 )
  tr_=$(cut -f1 "$R/row.tsv" | head -n 1)
  inv=$(grep -c 'Invalid read\|Invalid write\|uninitialised' "$R/valgrind.log" 2>/dev/null)
  errs=$(grep 'ERROR SUMMARY' "$R/valgrind.log" 2>/dev/null | tail -n 1 | sed 's/.*ERROR SUMMARY: //')
  words=$(head -n 1 "$R/row.tsv" | cut -f2)
  printf '%s\t%s\t%s\t%s\t%s\n' "$case" "$tr_" "${inv:-0}" "${errs:--}" "$(printf '%s' "$words" | cut -c1-300)" >> "$W/summary.tsv"
  python3 -I -B "$HERE/memfirst.py" "$R/valgrind.log" > "$R/memcheck.txt" 2>&1 < /dev/null
  echo "row $n $case: $tr_; error lines ${inv:-0}; $(date '+%H:%M:%S')"
done 3< "$LIST"
echo "refmem-cand done $n rows $(date '+%H:%M:%S')"
