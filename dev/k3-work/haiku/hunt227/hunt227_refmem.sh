#!/bin/sh
# hunt227_refmem.sh LIST (haiku, 27 Dec 2026; Opus, 27 Dec: the tool under memcheck on other refusing rows, one by one, in the night): for every
# case name in LIST (refmem-rows.txt, picked by hunt227_pick30.py), the row through the 227 tool under valgrind memcheck, as hunt227_toolmem.sh does
# for the refusal row bigint_into_pointer: the same tool C built with gcc -g -O0, the same wrapper, hunt_row.sh as the table runs it, the limit
# HUNT_ULIMIT_KB for the memcheck. Per row: refmem227/<case>/ (row.tsv with the tool's words, valgrind.log, memcheck.txt from memctx.py), and one
# line in refmem227/summary.tsv: case, translate, invalid reads, the ERROR SUMMARY, the words. Usage in the room:
#   ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt227_refmem.sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/hunt227/refmem-rows.txt
set -u
LIST=${1:?the list of case names}
H=/tmp/k3-haiku-hunt
HERE=$(cd "$(dirname "$0")" && pwd)
HUNT226=$(cd "$HERE/../hunt226" && pwd)
CK=$H/root227
W=$H/refmem227
FL='-pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -Wno-error=format-security -Wno-error=unused-result -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1'
rm -rf "$W"
mkdir -p "$W/tool" || exit 2
cp "$H/p227/lmx.c" "$H/p227/lmx.lmx" "$W/tool/" || exit 3
( cd "$W/tool" && gcc -g -O0 $FL -o lmx lmx.c -latomic -lm ) || { echo "TOOL DEBUG BUILD FAILED"; exit 4; }
S=$W/summary.tsv
printf 'case\ttranslate\tinvalid_reads\terror_summary\twords\n' > "$S"
n=0
while read -r case <&3; do
  [ -n "$case" ] || continue
  n=$((n + 1))
  line=$(grep -v '^#' "$CK/tools/lmx_dev/acceptance_cases.tsv" | awk -F'\t' -v c="$case" '$1 == c')
  if [ -z "$line" ]; then printf '%s\tNOCASE\t-\t-\t-\n' "$case" >> "$S"; continue; fi
  file=$(printf '%s' "$line" | cut -f2)
  entry=$(printf '%s' "$line" | cut -f3)
  group=$(printf '%s' "$entry" | cut -d'\' -f1)
  R=$W/$case
  mkdir -p "$R" || exit 2
  printf '#!/bin/sh\nexec valgrind --tool=memcheck --track-origins=yes --num-callers=30 --log-file=%s/valgrind.log "%s/tool/lmx" "$@"\n' "$R" "$W" > "$R/tool-under-valgrind.sh"
  chmod +x "$R/tool-under-valgrind.sh"
  LMX_TOOL_PATH="$R/tool-under-valgrind.sh" HUNT_ULIMIT_KB=4194304 sh "$HUNT226/hunt_row.sh" "$CK" "$CK/lmx-dev/kernel-3/tests/$file" "$group" "$R/row" < /dev/null > "$R/row.tsv" 2>&1
  tr_=$(cut -f1 "$R/row.tsv" | head -n 1)
  inv=$(grep -c 'Invalid read' "$R/valgrind.log" 2>/dev/null)
  errs=$(grep 'ERROR SUMMARY' "$R/valgrind.log" 2>/dev/null | tail -n 1 | sed 's/.*ERROR SUMMARY: //')
  words=$(head -n 1 "$R/row.tsv" | cut -f2)
  printf '%s\t%s\t%s\t%s\t%s\n' "$case" "$tr_" "${inv:-0}" "${errs:--}" "$words" >> "$S"
  python3 -I -B "$HERE/memctx.py" "$R/valgrind.log" > "$R/memcheck.txt" 2>&1 < /dev/null
  echo "row $n $case: invalid reads ${inv:-0}; $tr_ ($(date '+%H:%M:%S'))"
done 3< "$LIST"
echo "refmem done $n rows $(date '+%H:%M:%S')"
